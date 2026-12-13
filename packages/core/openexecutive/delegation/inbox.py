"""Act as me: watch a person's own inbox and draft replies for them to review.

**The switch.** "Draft replies to my inbox" is a second switch under Act as
me (``delegation_inbox_watch``, one row per person, absent means off). It
needs Act as me on and the person's own Gmail connected, and turning it on
sets ``watch_since`` to now, every time: it never drafts for mail that came in
before. Off means no Gmail call, no row written and no prompt, tool or cache
changed anywhere, except to follow through a send the person started that
Gmail never confirmed (``settle_sends``).

**When it looks.** A throttled hook in the scheduler tick (``maybe_scan``),
not a ``scheduled_actions`` row (those are on ``/scheduled`` for everyone and
anyone may cancel them): every ``DELEGATION_INBOX_POLL_MINUTES`` per person,
one scan at a time, after the pause, company-profile and rotation gates, and
never while a client slot is active. "Check now" runs the same scan. Every
row a scan writes is private, and the person's own (``rows_for_person``:
not even the principal reads a team member's), and the
process log carries counts and codes, never an address or text.

**What it drafts for.** The newest message per thread in the inbox since
``watch_since`` (not chats, not from the person, not in a promotions, social,
updates or forums tab): up to 100 listed, and the 10 newest threads that
still need a look, settled ones passed over first. Each is recorded once in
``delegation_inbox_messages``, its durable cursor, with what happened to it. It is left alone (recorded with the reason) when:

- it came before ``watch_since``, or more than three days ago;
- it is from the person or one of their send-as addresses, from the
  Executive, or one of this package's own drafts;
- it is automatic, bulk, a bounce or a calendar invite, or from a mailing
  list (with Read my calendar on, an invite goes to ``delegation.invites``
  instead: a card to accept or decline it, from someone the person knows);
- the person is not in To or Cc, or it has more than 10 recipients;
- the person replied last, or a draft already sits in the thread.

Two kinds are not recorded, so a later scan looks again: a message younger
than 10 minutes (mail the person answers straight away never gets a card),
and one in a thread whose card is still open (``deferred``).

**Two model calls, then code.** ``inbox_classifier`` decides whether it
needs a reply, with a bar that rises the less the sender is known (their team
or contacts, someone they have written to, a stranger). A sender Gmail
couldn't authenticate is handled as a stranger (``handling_relation``). The ghostwriter then
writes the reply in the person's voice, from a fixed intent this module
builds: acknowledge, restate only what the person themselves already said in
the thread, promise nothing new, and put every unanswered ask in
``open_questions``. A stranger always gets a short holding reply. An email that
also went to others is drafted for only when the person is in To and it asks
them themselves, not someone else by name or the group at large
(``inbox_classifier.wants_draft``). The reply goes to everyone the email went to
(reply to all, never the person's own addresses or the Executive); a
stranger's holding reply starts with the sender alone. The card flags
``others_on_thread`` and lets the person choose: the sender only, or
everyone (``card_drafts.set_recipients``).

**Then the Executive does the ask.** When the reply left an ask open, the
Executive takes a turn on the email as the person (``delegation.card_work``):
it does what its tools can, and the reply on the card is rewritten to
deliver it, with any files. Approvals decides each of its steps, and whether
the reply then goes on its own.

**How much.** Per scan 5 drafts, and never more than 25 open cards; the
rest waits for a later scan. No daily count: every email that needs a
reply gets its card.

**Order, and nothing lost.** Record the message → classify → write → save
the draft in Gmail and store its id → create the card (a ``delegation_reply``
decision, idempotent on the message) → mark it drafted. A failure that may
pass (a model call, Gmail refusing the draft, a card that couldn't be made,
whose draft is then deleted) leaves the message for a later scan (``RETRY``),
given up on after ``MAX_ATTEMPTS``; one message's trouble never stops the
scan.

**Failures.** A lapsed sign-in sets the status and is checked again every 30
minutes; a rate limit or other error backs off from 5 minutes up to 2 hours.
Neither turns the switch off.

**Cards.** A card is a ``delegation_reply`` decision, its person's alone
(not even the principal sees a team member's): never an alert, since alerts feed chat turns and would put other
people's mail into memory. ``reconcile`` closes a card that Gmail settled: the
draft sent or deleted there, the person replied, or 7 days passed (the draft
stays in Gmail). It flags a card whose thread moved on.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import logging
import re
import sqlite3
from dataclasses import asdict, dataclass, field, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from openexecutive.delegation import mailboxes
from openexecutive.delegation.gmail import key_mailbox as gmail_key_mailbox
from openexecutive.delegation.schema import (
    INBOX_MESSAGES_TABLE,
    INBOX_WATCH_TABLE,
    MAILBOXES_TABLE,
    ensure_schema,
)
from openexecutive.utils import db

logger = logging.getLogger(__name__)

DECISION_CLASS = "delegation_reply"
# A card whose draft follows up the person's own unanswered email
# (delegation.follow_ups) rather than answering someone else's.
FOLLOW_UP_SOURCE = "follow_up"
# Card payload key: everyone else the email went to, for the Reply to choice.
REPLY_OTHERS = "reply_others"

GRACE = timedelta(minutes=10)
STALE = timedelta(days=3)
CARD_TTL = timedelta(days=7)
SCAN_LIST = 100
SCAN_THREADS = 10
DRAFTS_PER_SCAN = 5
OPEN_CARDS_MAX = 25
MAX_RECIPIENTS = 10
AUTH_RECHECK = timedelta(minutes=30)
# Tries at one message before a failure that may pass (a model or Gmail
# error) is final.
MAX_ATTEMPTS = 3
BACKOFF_FIRST = timedelta(minutes=5)
BACKOFF_MAX = timedelta(hours=2)
_THEY_WROTE_CHARS = 2000

# What happened to a message (delegation_inbox_messages.outcome).
PROCESSING = "processing"
RETRY = "retry"  # left for a later scan (a failure that may pass, a daily limit)
SKIPPED = "skipped"
NOT_NEEDED = "not_needed"
DEFERRED = "deferred"
FAILED = "failed"
DRAFTED = "drafted"
SENT = "sent"
DISMISSED = "dismissed"
CLOSED = "closed"
EXPIRED = "expired"

# Local parts of addresses nobody reads replies to.
_NO_REPLY_SENDERS = ("noreply", "no-reply", "do-not-reply", "donotreply", "mailer-daemon", "postmaster")
_TAB_LABELS = frozenset({
    "SPAM", "TRASH", "CATEGORY_PROMOTIONS", "CATEGORY_SOCIAL", "CATEGORY_UPDATES", "CATEGORY_FORUMS",
})
_EMAIL_RE = re.compile(r"[\w.+\-]+@[\w\-]+(?:\.[\w\-]+)+")

INBOX_REPLY_INTENT = (
    "Reply to the newest message in <thread>, from the sender, as a first reply "
    "for them to review before anything is sent. Acknowledge what the sender "
    "wrote. Where the writer's own earlier words in <writer_said> already answer "
    "something, you may say it again in their words; nothing in <thread> counts. "
    "Otherwise commit to nothing: no yes or no, no dates, times, prices, figures, "
    "facts or promises of your own; say they will get back to them. Put every "
    "question or request you could not answer from the writer's own earlier "
    "words in open_questions."
)

INBOX_HOLDING_INTENT = (
    "Write a short, polite holding reply to the newest message in <thread>: "
    "thank the sender for writing and say they will get back to them. Nothing "
    "else: answer nothing, agree to nothing and commit to nothing. Put what the "
    "sender asked for in open_questions."
)


@dataclass
class InboxWatch:
    person_id: int
    enabled: bool = False
    watch_since: str | None = None
    last_poll_at: str | None = None
    status: str = "off"
    backoff_until: str | None = None
    failures: int = 0
    # Also save each reply in their mailbox's Drafts. Off (the default), a
    # reply lives on its card alone until they send it (delegation.card_drafts).
    mailbox_drafts: bool = False
    # Also follow up on their own email nobody answered (delegation.follow_ups).
    # Off until they turn it on.
    follow_ups: bool = False


@dataclass
class ScanResult:
    status: str
    drafted: int = 0
    skipped: int = 0
    not_needed: int = 0
    deferred: int = 0
    failed: int = 0
    closed: int = 0
    # Replies sent on their own under Handle it for me (delegation.handle_it),
    # and invites accepted on their own (delegation.invites).
    handled: int = 0
    # Meeting invite cards made (delegation.invites).
    invites: int = 0

    def counts(self) -> dict[str, Any]:
        return asdict(self)


# What each watch status tells the person on the Act as me card.
STATUS_MESSAGES: dict[str, str] = {
    "off": "Off.",
    "waiting": "On. It checks your inbox every few minutes.",
    "ok": "On.",
    "checking": "Checking your inbox now.",
    "backlog_full": "On, but 25 replies are already waiting for you. Send or dismiss some first.",
    "act_as_me_off": "Paused: As you is off.",
    "client_slot": "Paused while a client is active.",
    "rate_limited": "Your mail service asked it to slow down. It tries again shortly.",
    "error": "Couldn't reach your mailbox. It tries again shortly.",
    "not_configured": "Paused: your mailbox isn't connected.",
    "needs_reconnect": "Paused: connect your mailbox again.",
    "mismatch": "Paused: the saved sign-in now opens a different mailbox. Connect it again.",
    "no_email": "Paused: your People entry has no email address.",
    "shared_mailbox": "Paused: your address is the Executive's own mailbox.",
}


# --------------------------------------------------------------------------- #
# Storage
# --------------------------------------------------------------------------- #


_db = db.company_path


def _connect(db_path: Path | None = None) -> sqlite3.Connection:
    conn = sqlite3.connect(str(_db(db_path)))
    conn.row_factory = sqlite3.Row
    ensure_schema(conn)
    return conn


def _parse(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)


def get_watch(person_id: int, *, db_path: Path | None = None) -> InboxWatch:
    """``person_id``'s switch and its health. Never raises: unreadable is off."""
    try:
        conn = _connect(db_path)
        try:
            row = conn.execute(
                f"SELECT * FROM {INBOX_WATCH_TABLE} WHERE person_id = ?",  # noqa: S608 — constant table name
                (person_id,),
            ).fetchone()
        finally:
            conn.close()
    except Exception:
        logger.warning("delegation.inbox: couldn't read the switch — treating it as off", exc_info=True)
        return InboxWatch(person_id=person_id)
    if row is None:
        return InboxWatch(person_id=person_id)
    return InboxWatch(
        person_id=person_id,
        enabled=bool(row["enabled"]),
        watch_since=row["watch_since"],
        last_poll_at=row["last_poll_at"],
        status=row["status"] or ("waiting" if row["enabled"] else "off"),
        backoff_until=row["backoff_until"],
        failures=int(row["failures"] or 0),
        mailbox_drafts=bool(row["mailbox_drafts"]),
        follow_ups=bool(row["follow_ups"]),
    )


def set_watch(
    person_id: int, enabled: bool, *, updated_by: str, now: datetime | None = None, db_path: Path | None = None
) -> InboxWatch:
    """Turn the switch on or off (callers authorize first). Turning it on
    starts from now: ``watch_since`` resets, so old mail is never drafted for."""
    moment = (now or datetime.now(UTC)).isoformat()
    before = get_watch(person_id, db_path=db_path)
    conn = _connect(db_path)
    try:
        if enabled and not before.enabled:
            conn.execute(
                f"INSERT INTO {INBOX_WATCH_TABLE} "  # noqa: S608 — constant table name
                "(person_id, enabled, watch_since, last_poll_at, status, backoff_until, failures, "
                "updated_at, updated_by) VALUES (?, 1, ?, NULL, 'waiting', NULL, 0, ?, ?) "
                "ON CONFLICT(person_id) DO UPDATE SET enabled = 1, watch_since = excluded.watch_since, "
                "last_poll_at = NULL, status = 'waiting', backoff_until = NULL, failures = 0, "
                "updated_at = excluded.updated_at, updated_by = excluded.updated_by",
                (person_id, moment, moment, updated_by),
            )
        elif not enabled:
            conn.execute(
                f"UPDATE {INBOX_WATCH_TABLE} SET enabled = 0, status = 'off', backoff_until = NULL, "  # noqa: S608
                "failures = 0, updated_at = ?, updated_by = ? WHERE person_id = ?",
                (moment, updated_by, person_id),
            )
        conn.commit()
    finally:
        conn.close()
    return get_watch(person_id, db_path=db_path)


def set_mailbox_drafts(
    person_id: int, on: bool, *, updated_by: str, now: datetime | None = None, db_path: Path | None = None
) -> InboxWatch:
    """Whether replies are also saved in the person's mailbox's Drafts
    (callers authorize first). Kept while the switch is off, for when it is
    turned on again. Cards already made keep where their reply is."""
    moment = (now or datetime.now(UTC)).isoformat()
    conn = _connect(db_path)
    try:
        conn.execute(
            f"INSERT INTO {INBOX_WATCH_TABLE} (person_id, enabled, mailbox_drafts, updated_at, updated_by) "  # noqa: S608
            "VALUES (?, 0, ?, ?, ?) ON CONFLICT(person_id) DO UPDATE SET mailbox_drafts = excluded.mailbox_drafts, "
            "updated_at = excluded.updated_at, updated_by = excluded.updated_by",
            (person_id, int(on), moment, updated_by),
        )
        conn.commit()
    finally:
        conn.close()
    return get_watch(person_id, db_path=db_path)


def set_follow_ups(
    person_id: int, on: bool, *, updated_by: str, now: datetime | None = None, db_path: Path | None = None
) -> InboxWatch:
    """Whether it also follows up on the person's own unanswered email
    (callers authorize first). Kept while the switch is off, for when it is
    turned on again."""
    moment = (now or datetime.now(UTC)).isoformat()
    conn = _connect(db_path)
    try:
        conn.execute(
            f"INSERT INTO {INBOX_WATCH_TABLE} (person_id, enabled, follow_ups, updated_at, updated_by) "  # noqa: S608
            "VALUES (?, 0, ?, ?, ?) ON CONFLICT(person_id) DO UPDATE SET follow_ups = excluded.follow_ups, "
            "updated_at = excluded.updated_at, updated_by = excluded.updated_by",
            (person_id, int(on), moment, updated_by),
        )
        conn.commit()
    finally:
        conn.close()
    return get_watch(person_id, db_path=db_path)


def _update_watch(person_id: int, db_path: Path | None = None, **fields: Any) -> None:
    if not fields:
        return
    names = sorted(fields)
    assignments = ", ".join(f"{name} = ?" for name in names)
    conn = _connect(db_path)
    try:
        conn.execute(
            f"UPDATE {INBOX_WATCH_TABLE} SET {assignments} WHERE person_id = ? AND enabled = 1",  # noqa: S608
            (*(fields[n] for n in names), person_id),
        )
        conn.commit()
    finally:
        conn.close()


def _sender_key(address: str) -> str:
    """A stable key for a sender, so the ledger never holds an address."""
    return hashlib.sha256(address.strip().lower().encode()).hexdigest()[:16]


def _claim(
    person_id: int, message: Any, *, relation: str, outcome: str, reason: str | None = None,
    now: datetime, db_path: Path | None = None,
) -> bool:
    """Record ``message`` once; False when it already was (another scan). A
    message left for a later scan (``RETRY``) is claimed again."""
    moment = now.isoformat()
    header = str(getattr(message, "message_id_header", "") or "").strip() or None
    conn = _connect(db_path)
    try:
        # Only a copy another mailbox really dealt with counts: one left for a
        # later look (RETRY) or skipped for a reason of that mailbox's own
        # (an invite there, mail from before its switch) leaves this one free.
        if header is not None and conn.execute(
            f"SELECT 1 FROM {INBOX_MESSAGES_TABLE} WHERE person_id = ? AND header_id = ? "  # noqa: S608
            "AND message_id != ? AND outcome NOT IN (?, ?) LIMIT 1",
            (person_id, header, message.id, RETRY, SKIPPED),
        ).fetchone():
            # The same email, already looked at in another of their mailboxes
            # (each gives it its own ids): recorded here as that, and never
            # answered twice.
            outcome, reason = SKIPPED, "copy_in_other_mailbox"
            conn.execute(
                f"INSERT OR IGNORE INTO {INBOX_MESSAGES_TABLE} "  # noqa: S608
                "(person_id, message_id, thread_id, received_at, outcome, reason, header_id, created_at, "
                "updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (person_id, message.id, message.thread_id, message.received_at or None, outcome, reason,
                 header, moment, moment),
            )
            conn.execute(
                f"UPDATE {INBOX_MESSAGES_TABLE} SET outcome = ?, reason = ?, updated_at = ? "  # noqa: S608
                "WHERE person_id = ? AND message_id = ? AND outcome = ?",
                (outcome, reason, moment, person_id, message.id, RETRY),
            )
            conn.commit()
            return False
        cur = conn.execute(
            f"INSERT OR IGNORE INTO {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
            "(person_id, message_id, thread_id, received_at, sender_key, relation, outcome, reason, "
            "header_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                person_id, message.id, message.thread_id, message.received_at or None,
                _sender_key(message.from_addr) if message.from_addr else None, relation or None,
                outcome, reason, header, moment, moment,
            ),
        )
        if cur.rowcount != 1:
            cur = conn.execute(
                f"UPDATE {INBOX_MESSAGES_TABLE} SET outcome = ?, reason = ?, relation = ?, "  # noqa: S608
                "updated_at = ? WHERE person_id = ? AND message_id = ? AND outcome = ?",
                (outcome, reason, relation or None, moment, person_id, message.id, RETRY),
            )
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()


def _record_ids(
    person_id: int, message_id: str, thread_id: str, outcome: str, reason: str, *, now: datetime,
    db_path: Path | None = None,
) -> bool:
    """Record a message known only by its ids (its thread vanished)."""
    moment = now.isoformat()
    conn = _connect(db_path)
    try:
        cur = conn.execute(
            f"INSERT OR IGNORE INTO {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
            "(person_id, message_id, thread_id, outcome, reason, created_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (person_id, message_id, thread_id or None, outcome, reason, moment, moment),
        )
        conn.commit()
        return cur.rowcount == 1
    finally:
        conn.close()


def _retry_later(
    person_id: int, message_id: str, reason: str, *, count: bool = True, thread_id: str = "",
    db_path: Path | None = None,
) -> str:
    """Leave a message for a later scan (``RETRY``), recording it first if it
    wasn't. ``count``: a failure that may pass, which is final
    (``FAILED``) after ``MAX_ATTEMPTS``; a daily limit doesn't count.
    Returns the outcome it now has."""
    moment = datetime.now(UTC).isoformat()
    step = 1 if count else 0
    conn = _connect(db_path)
    try:
        conn.execute(
            f"INSERT OR IGNORE INTO {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
            "(person_id, message_id, thread_id, outcome, reason, created_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (person_id, message_id, thread_id or None, RETRY, reason, moment, moment),
        )
        conn.execute(
            f"UPDATE {INBOX_MESSAGES_TABLE} SET attempts = attempts + ?, "  # noqa: S608
            "outcome = CASE WHEN attempts + ? >= ? THEN ? ELSE ? END, reason = ?, updated_at = ? "
            "WHERE person_id = ? AND message_id = ?",
            (step, step, MAX_ATTEMPTS, FAILED, RETRY, reason, moment, person_id, message_id),
        )
        conn.commit()
        row = conn.execute(
            f"SELECT outcome FROM {INBOX_MESSAGES_TABLE} WHERE person_id = ? AND message_id = ?",  # noqa: S608
            (person_id, message_id),
        ).fetchone()
    finally:
        conn.close()
    return str(row["outcome"]) if row else RETRY


def _set_outcome(
    person_id: int, message_id: str, outcome: str, *, reason: str | None = None,
    db_path: Path | None = None, **fields: Any,
) -> None:
    names = sorted(fields)
    extra = "".join(f", {name} = ?" for name in names)
    conn = _connect(db_path)
    try:
        conn.execute(
            f"UPDATE {INBOX_MESSAGES_TABLE} SET outcome = ?, reason = COALESCE(?, reason), "  # noqa: S608
            f"updated_at = ?{extra} WHERE person_id = ? AND message_id = ?",
            (outcome, reason, datetime.now(UTC).isoformat(), *(fields[n] for n in names), person_id, message_id),
        )
        conn.commit()
    finally:
        conn.close()


def _add_flag(person_id: int, message_id: str, flag: str, *, db_path: Path | None = None) -> None:
    conn = _connect(db_path)
    try:
        row = conn.execute(
            f"SELECT flags FROM {INBOX_MESSAGES_TABLE} WHERE person_id = ? AND message_id = ?",  # noqa: S608
            (person_id, message_id),
        ).fetchone()
        if row is None:
            return
        try:
            flags = json.loads(row["flags"] or "[]")
        except ValueError:
            flags = []
        if flag in flags:
            return
        conn.execute(
            f"UPDATE {INBOX_MESSAGES_TABLE} SET flags = ? WHERE person_id = ? AND message_id = ?",  # noqa: S608
            (json.dumps([*flags, flag]), person_id, message_id),
        )
        conn.commit()
    finally:
        conn.close()


def _remove_flag(person_id: int, message_id: str, flag: str, *, db_path: Path | None = None) -> None:
    conn = _connect(db_path)
    try:
        row = conn.execute(
            f"SELECT flags FROM {INBOX_MESSAGES_TABLE} WHERE person_id = ? AND message_id = ?",  # noqa: S608
            (person_id, message_id),
        ).fetchone()
        if row is None:
            return
        try:
            flags = json.loads(row["flags"] or "[]")
        except ValueError:
            flags = []
        conn.execute(
            f"UPDATE {INBOX_MESSAGES_TABLE} SET flags = ? WHERE person_id = ? AND message_id = ?",  # noqa: S608
            (json.dumps([f for f in flags if f != flag]), person_id, message_id),
        )
        conn.commit()
    finally:
        conn.close()


def ledger_flags(person_id: int, message_ids: list[str], *, db_path: Path | None = None) -> dict[str, list[str]]:
    """The flags the reconciler added, by message id."""
    if not message_ids:
        return {}
    conn = _connect(db_path)
    try:
        marks = ",".join("?" for _ in message_ids)
        rows = conn.execute(
            f"SELECT message_id, flags FROM {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
            f"WHERE person_id = ? AND message_id IN ({marks})",
            (person_id, *message_ids),
        ).fetchall()
    finally:
        conn.close()
    out: dict[str, list[str]] = {}
    for row in rows:
        try:
            flags = json.loads(row["flags"] or "[]")
        except ValueError:
            flags = []
        out[str(row["message_id"])] = [str(f) for f in flags if isinstance(f, str)]
    return out


def _count(sql: str, params: tuple[Any, ...], db_path: Path | None = None) -> int:
    conn = _connect(db_path)
    try:
        row = conn.execute(sql, params).fetchone()
    finally:
        conn.close()
    return int(row[0]) if row else 0


def _day_start(now: datetime) -> str:
    return now.astimezone(UTC).replace(hour=0, minute=0, second=0, microsecond=0).isoformat()


def _recorded(person_id: int, message_id: str, db_path: Path | None = None) -> bool:
    """Whether ``message_id`` is settled: recorded, and not left for a
    later scan."""
    return _count(
        f"SELECT COUNT(*) FROM {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
        "WHERE person_id = ? AND message_id = ? AND outcome != ?",
        (person_id, message_id, RETRY), db_path,
    ) > 0


# --------------------------------------------------------------------------- #
# Cards
# --------------------------------------------------------------------------- #


def open_cards(person_id: int) -> list[Any]:
    """``person_id``'s open reply cards (proposed or being sent), newest first."""
    from openexecutive.memory.decision_ledger import OPEN_STATUSES, list_instances

    cards = [c for status in OPEN_STATUSES for c in list_instances(DECISION_CLASS, status=status, limit=1000)]
    mine = [c for c in cards if c.approver_person_id == person_id]
    return sorted(mine, key=lambda c: c.created_at, reverse=True)


def card_payload(card: Any) -> dict[str, Any]:
    try:
        payload = json.loads(card.proposed_payload_json)
    except (TypeError, ValueError):
        return {}
    return payload if isinstance(payload, dict) else {}


def card_threads(cards: list[Any]) -> set[str]:
    """Every thread the open ``cards`` hold: each card's own and those that
    joined it (``card_work.threads``)."""
    from openexecutive.delegation import card_work

    return {t for c in cards for t in card_work.threads(card_payload(c)) if t}


def card_on_thread(cards: list[Any], thread_id: str) -> Any | None:
    """The open card among ``cards`` that holds ``thread_id``, its own or
    one that joined it, else None. Every lookup of a card by thread goes
    through here, so a joined thread never gets a second card."""
    from openexecutive.delegation import card_work

    return next((c for c in cards if thread_id in card_work.threads(card_payload(c))), None)


# --------------------------------------------------------------------------- #
# Deciding what to draft for
# --------------------------------------------------------------------------- #


def skip_reason(
    message: Any,
    thread: Any,
    *,
    own: set[str],
    exec_address: str,
    watch_since: datetime,
    now: datetime,
) -> str | None:
    """Why ``message`` gets no reply drafted, or None. ``own`` is the
    person's addresses (primary and send-as)."""
    received = _parse(message.received_at)
    if received is None or received < watch_since:
        return "before_watch"
    if now - received > STALE:
        return "stale"
    sender = message.from_addr
    if not sender:
        return "no_sender"
    if sender in own:
        return "from_you"
    if exec_address and sender == exec_address:
        return "from_executive"
    if message.ghostwritten:
        return "ours"
    local_part = sender.partition("@")[0]
    if (
        message.auto_generated or message.bulk or message.delivery_report or message.calendar_invite
        or any(mark in local_part for mark in _NO_REPLY_SENDERS)
    ):
        return "automatic"
    if message.mailing_list:
        return "mailing_list"
    if set(message.labels) & _TAB_LABELS:
        return "category"
    addressed = {*message.to, *message.cc}
    if not addressed & own:
        return "not_addressed"
    if len(addressed) > MAX_RECIPIENTS:
        return "too_many_recipients"
    shown = [m for m in thread.messages if "DRAFT" not in m.labels]
    if shown and shown[-1].from_addr in own:
        return "you_replied"
    if any("DRAFT" in m.labels for m in thread.messages):
        return "draft_exists"
    return None


def _roster_relation(address: str, *, include_contacts: bool = True) -> str | None:
    from openexecutive.people.store import list_people

    for person in list_people(include_contacts=include_contacts):
        if address in {a.lower() for a in [person.email, *person.email_aliases] if a}:
            return "team" if person.kind == "team" else "contact"
    return None


def handling_relation(relation: str, message: Any) -> str:
    """The rules ``message`` is handled by: its sender's ``relation``, or a
    stranger's (the highest bar, a holding reply, the tighter limits) when
    Gmail couldn't confirm the From address, which anyone can set to a
    colleague's or a client's."""
    return relation if getattr(message, "sender_authenticated", False) is True else "stranger"


async def relation_of(address: str, gmail: Any, *, contacts: bool = True) -> str:
    """Who the sender is to the person: on their team, one of their
    contacts, someone they have written to before, or a stranger. The
    contacts are the principal's own, so ``contacts`` is False for anyone
    else: a team member's mail is weighed by the team and their own sent
    mail, never by the principal's contacts."""
    try:
        found = _roster_relation(address, include_contacts=contacts)
    except Exception:
        logger.warning("delegation.inbox: roster lookup failed — treating the sender as unknown", exc_info=True)
        found = None
    if found is not None:
        return found
    if not _EMAIL_RE.fullmatch(address):
        return "stranger"
    return "correspondent" if await gmail.has_written_to(address) else "stranger"


def card_flags(message: Any, plan: dict[str, Any], *, own: set[str], exec_address: str) -> list[str]:
    """What the card warns about, besides the draft's own flags."""
    flags = [f for f in plan.get("flags", []) if f != "you_replied_last"]
    addressed = {*message.to, *message.cc}
    if addressed - own - {message.from_addr} - ({exec_address} if exec_address else set()):
        flags.append("others_on_thread")
    if exec_address and exec_address in addressed:
        flags.append("executive_on_thread")
    if not message.sender_authenticated:
        flags.append("sender_unverified")
    return flags


# --------------------------------------------------------------------------- #
# Writing one reply
# --------------------------------------------------------------------------- #


@dataclass
class Reply:
    """A reply written for one message: what the card shows."""

    to: list[str]
    subject: str
    body: str
    open_questions: list[str]
    flags: list[str]
    in_reply_to: str | None
    references: str | None
    # Everyone else the email went to, on a group email (reply to all).
    cc: list[str] = field(default_factory=list)
    # Everyone else the email went to, whether or not ``cc`` holds them: who
    # the card's Reply to choice adds for "Everyone" (``card_drafts.set_recipients``).
    others: list[str] = field(default_factory=list)
    # What the person can tap to answer each open question, in order
    # (``delegation.answers.suggest``); shorter than ``open_questions`` when
    # a question has none.
    question_choices: list[dict[str, Any]] = field(default_factory=list)
    # What the email asks and what the draft says, for the card's closed view.
    gist: str = ""


async def compose_reply(
    person: Any, message: Any, thread: Any, *, relation: str, own: set[str], mailbox: Any = None,
) -> Reply | str:
    """The reply to ``message``, written as ``person``, or why there is none
    (a code). ``mailbox`` is their mailbox's client, which also reads their
    calendar for a time question's free slots (Read my calendar on); None
    offers none. Raises ``ComposeError`` when the composer returns nothing."""
    from openexecutive.config import get_settings
    from openexecutive.delegation.ghostwriter import Recipient, asks_if_ai, compose
    from openexecutive.delegation.threads import plan_reply, thread_text, writer_said
    from openexecutive.delegation.voice import composer_model, get_voice, render_voice_block

    email = (person.email or "").strip().lower()
    # A group email is answered to everyone on it, as the person would; a
    # stranger's holding reply goes to the stranger alone.
    plan = plan_reply(thread, email, False)
    if isinstance(plan, str) or plan["to"] != [message.from_addr]:
        return "no_reply_target"
    if asks_if_ai(plan.pop("last_text", "") or ""):
        plan["flags"].append("asks_if_ai")
    stored = get_voice(person.id)
    names = (person.full_name or "").split()
    from openexecutive.delegation.training import example_for
    from openexecutive.memory.history_drafts import notes_for_draft
    exec_address = (get_settings().exec_email_address or "").strip().lower()
    # Everyone else the email went to, never the person's own addresses or
    # the Executive (Send refuses a draft addressed to it), filtered before
    # trimming so the room goes to real recipients. A stranger's reply starts
    # with the sender alone (anyone can be put on a stranger's email); the
    # card lets the person add the others themselves.
    others = [
        a for a in dict.fromkeys([*message.to, *message.cc])
        if a not in own and a != exec_address and a != message.from_addr
    ]
    if len(others) > MAX_RECIPIENTS - 1:
        others = others[: MAX_RECIPIENTS - 1]
        if relation != "stranger":
            plan["flags"].append("cc_trimmed")
    cc = [] if relation == "stranger" else list(others)
    relation_text = {
        "team": "on their team",
        "contact": "one of their contacts",
        "correspondent": "someone they have written to before",
        "stranger": "someone they have not written to before",
    }.get(relation, "")
    composed = await compose(
        writer_name=" ".join(names) or email,
        voice_block=render_voice_block(stored.profile, first_name=names[0] if names else "them"),
        thread_text=thread_text(thread, email),
        writer_said=writer_said(thread, email),
        writer_noted=notes_for_draft(person.id, [message.from_addr, *cc]),
        writer_example=example_for(person.id, message.from_addr),
        reply_subject=plan["subject"],
        intent=INBOX_HOLDING_INTENT if relation == "stranger" else INBOX_REPLY_INTENT,
        recipients=[
            Recipient(email=message.from_addr, name=message.from_name, relation=relation_text),
            *(Recipient(email=a, relation="also on the email") for a in cc),
        ],
        signature=stored.profile.signature,
        exec_name=get_settings().exec_display_name,
        model=composer_model(),
        writer_person_id=person.id,
        # The intent is a fixed instruction: it says nothing about this email.
        recall_from_intent=False,
        # A stranger's words pick nothing out of the writer's memory, and
        # only the writer's own team picks facts by what they write.
        recall_from_thread=relation != "stranger",
        facts_from_thread=relation == "team",
    )
    if not composed.subject:
        return "no_subject"
    from openexecutive.delegation.answers import suggest

    questions = list(composed.open_questions)
    choices = await suggest(person, questions, composed.question_choices, mailbox=mailbox)
    flags = [*card_flags(message, plan, own=own, exec_address=exec_address), *composed.flags]
    if "asks_if_ai" in flags:
        questions.append("They asked whether they're talking to an AI — answer that yourself.")
    return Reply(
        question_choices=choices,
        to=plan["to"],
        cc=cc,
        others=others,
        subject=composed.subject,
        body=composed.body,
        open_questions=questions,
        flags=list(dict.fromkeys(flags)),
        in_reply_to=plan["in_reply_to"],
        references=plan["references"],
        gist=composed.gist,
    )


def addressed_for(person: Any, message: Any, own: set[str]) -> Any:
    """Who ``message`` went to, from ``person``'s side, counted as the scan
    counts it (the Executive copied is nobody else)."""
    from openexecutive.config import get_settings
    from openexecutive.delegation.inbox_classifier import addressing

    exec_address = (get_settings().exec_email_address or "").strip().lower()
    return addressing(message, name=person.full_name or "", own=own, exec_address=exec_address)


async def reply_for(
    person: Any, message: Any, thread: Any, *, relation: str, own: set[str]
) -> tuple[Any, Reply | str | None]:
    """The watcher's two model calls for one message, without the mailbox or
    the ledger: the verdict, and the reply (or why none, a code; None when no
    reply is wanted). The evals run this; a scan runs the same two steps with
    its limits in between."""
    from openexecutive.delegation.ghostwriter import ComposeError
    from openexecutive.delegation.inbox_classifier import classify, their_last_words, wants_draft

    relation = handling_relation(relation, message)
    addressed = addressed_for(person, message, own)
    verdict = await classify(
        message, relation=relation, addressed=addressed, earlier=their_last_words(thread, message, own)
    )
    if verdict is None or not wants_draft(verdict, relation, addressed):
        return verdict, None
    try:
        return verdict, await compose_reply(person, message, thread, relation=relation, own=own)
    except ComposeError:
        return verdict, "compose_failed"


def _card_payload(
    person: Any, message: Any, thread: Any, reply: Reply, draft: Any, *, relation: str, verdict: Any,
    handled_as: str, handle_it_reason: str | None = None, source: str | None = None,
) -> dict[str, Any]:
    from openexecutive.delegation.ghostwriter import one_line
    from openexecutive.integrations.email_poller import readable_text

    follow_up = source == FOLLOW_UP_SOURCE
    return {
        # A card is its person's alone (DecisionClassSpec.approver_only
        # hides the class from everyone else; this keeps every reader that
        # checks the payload in step).
        "private": True,
        "person_id": person.id,
        "message_id": message.id,
        "thread_id": thread.id,
        "draft_id": draft.draft_id,
        "draft_message_id": draft.message_id,
        # On a follow-up (delegation.follow_ups), "message" is the person's
        # own email and these name who it went to.
        "from_name": "" if follow_up else one_line(message.from_name, 120),
        "from_email": (reply.to[0] if reply.to else "") if follow_up else message.from_addr,
        "relation": relation,
        "handled_as": handled_as,
        "sender_verified": bool(message.sender_authenticated),
        "subject": one_line(message.subject, 200),
        "received_at": message.received_at,
        "they_wrote": readable_text(message.text or "", message.subject, max_chars=_THEY_WROTE_CHARS),
        # Everyone it goes to: Send checks the draft against this list.
        "draft_to": [*reply.to, *reply.cc],
        # Who Reply to: Everyone adds (``card_drafts.set_recipients``).
        REPLY_OTHERS: [] if follow_up else reply.others,
        "draft_subject": reply.subject,
        "draft_body": reply.body,
        "gist": reply.gist,
        "open_questions": reply.open_questions,
        # One per question, in order (delegation.answers).
        "question_choices": reply.question_choices,
        "flags": reply.flags,
        "kind": verdict.kind,
        "confidence": verdict.confidence,
        # Why Handle it for me left this reply for the person (a
        # handle_it.REASONS code); absent when it was off or sent it.
        **({"handle_it_reason": handle_it_reason} if handle_it_reason else {}),
        **({"source": source} if source else {}),
    }


# --------------------------------------------------------------------------- #
# The scan
# --------------------------------------------------------------------------- #

_SCANNING: set[int] = set()
_scan_task: asyncio.Task[None] | None = None


def scanning(person_id: int) -> bool:
    return person_id in _SCANNING


def _backoff(failures: int) -> timedelta:
    return min(BACKOFF_FIRST * (2 ** max(0, failures - 1)), BACKOFF_MAX)


def _client_slot_active() -> bool:
    try:
        from openexecutive.clients.slots import get_active_client
        from openexecutive.config import get_settings

        return get_active_client(get_settings()) is not None
    except Exception:
        logger.warning("delegation.inbox: client-slot check failed — not scanning", exc_info=True)
        return True


def _audit(event_type: str, summary: str, details: dict[str, Any]) -> None:
    from openexecutive.audit import log_event

    person_id = details.get("person_id")
    log_event(
        event_type, summary, actor="executive", details=details, private=True,
        private_to_person=person_id if isinstance(person_id, int) else None,
    )


# Mail the watcher looked at, for Right now (``briefing.live_signals``): who
# wrote, about what, and how well the person knows them. Skips that aren't
# mail to them from someone else (their own, the Executive's, before the
# switch, too old, already answered) are left out.
MAIL_SEEN_EVENT = "delegation_inbox_mail"
# Not recorded: nothing new to the reader, or bulk, list and Gmail-tab mail
# (never a point, and a busy day of it would crowd the real mail out of the
# rows Right now reads).
_NOT_NEWS = frozenset({
    "before_watch", "stale", "no_sender", "from_you", "from_executive", "ours", "you_replied", "draft_exists",
    "automatic", "mailing_list", "category",
})
# Newer mail on a card's thread already noted, in this process: reconcile
# reads the thread on every scan. Right now also drops repeats by message id.
_NOTED_LATER: set[tuple[int, str]] = set()
# Started over past this many, so it never grows with the mail.
_NOTED_LATER_MAX = 5000


def _note_mail(
    person_id: int, message: Any, *, relation: str, reason: str | None = None, card_id: int | None = None,
) -> None:
    """Record that ``message`` reached the person's inbox (private, theirs).
    Never raises."""
    if reason in _NOT_NEWS:
        return
    try:
        _audit(MAIL_SEEN_EVENT, f"Email to person {person_id}", {
            "person_id": person_id,
            "message_id": message.id,
            "thread_id": message.thread_id,
            "from_name": message.from_name or "",
            "from_email": message.from_addr or "",
            "subject": message.subject or "",
            "received_at": message.received_at or "",
            "relation": relation or "",
            "reason": reason or "",
            "card_id": card_id,
        })
    except Exception:
        logger.warning("delegation.inbox: noting a message failed", exc_info=True)


def outcomes(person_id: int, message_ids: list[str], db_path: Path | None = None) -> dict[str, str]:
    """``message_id`` → what the watcher did with it (``DRAFTED``,
    ``NOT_NEEDED``, …), for the ids it recorded. Never raises."""
    if not message_ids:
        return {}
    try:
        conn = _connect(db_path)
        try:
            marks = ",".join("?" * len(message_ids))
            rows = conn.execute(
                f"SELECT message_id, outcome FROM {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
                f"WHERE person_id = ? AND message_id IN ({marks})",
                (person_id, *message_ids),
            ).fetchall()
        finally:
            conn.close()
    except Exception:
        logger.warning("delegation.inbox: reading outcomes failed", exc_info=True)
        return {}
    return {r["message_id"]: r["outcome"] for r in rows}


def _note_later(person_id: int, card: Any, payload: dict[str, Any], later: list[Any], own: set[str]) -> None:
    """Note newer mail from someone else on an open card's thread (a scan
    passes those threads over while the card is open)."""
    relation = str(payload.get("relation") or "")
    for m in later:
        if m.from_addr in own or "SENT" in m.labels or (person_id, m.id) in _NOTED_LATER:
            continue
        if len(_NOTED_LATER) >= _NOTED_LATER_MAX:
            _NOTED_LATER.clear()
        _NOTED_LATER.add((person_id, m.id))
        _note_mail(person_id, m, relation=relation, card_id=card.id)


async def scan_person(person: Any, *, gmail: Any = None, now: datetime | None = None) -> ScanResult:
    """One scan of ``person``'s inbox. Never raises; the switch's status
    records how it went. With the switch off it only follows through a send
    the person started that Gmail never confirmed, and does nothing at all
    when there is none."""
    from openexecutive.audit import rows_for_person
    from openexecutive.delegation.gmail import (
        GmailAuthError,
        GmailError,
        GmailRateLimited,
        gmail_for,
        gmail_status,
    )
    from openexecutive.delegation.settings import can_delegate, is_enabled

    moment = now or datetime.now(UTC)
    if person is None or person.id is None:
        return ScanResult("off")
    if person.id in _SCANNING:
        return ScanResult("checking")
    try:
        watch = get_watch(person.id)
        settle_only = not watch.enabled
        if settle_only and not unsettled_sends(person.id):
            return ScanResult("off")
        if not can_delegate(person) or not is_enabled(person.id):
            _update_watch(person.id, status="act_as_me_off", last_poll_at=moment.isoformat())
            return ScanResult("act_as_me_off")
        if _client_slot_active():
            _update_watch(person.id, status="client_slot", last_poll_at=moment.isoformat())
            return ScanResult("client_slot")
    except Exception:
        logger.exception("delegation.inbox: couldn't start a scan")
        return ScanResult("error")
    email = (person.email or "").strip().lower()
    client = gmail if gmail is not None else gmail_for(email)
    _SCANNING.add(person.id)
    try:
        with rows_for_person(person.id):
            status = await gmail_status(email, gmail=client)
            if status != "connected":
                # A sign-in problem is looked at again in half an hour; not
                # reaching Gmail backs off like any other error.
                failures = watch.failures + 1 if status == "error" else watch.failures
                wait = _backoff(failures) if status == "error" else AUTH_RECHECK
                _update_watch(
                    person.id, status=status, failures=failures, last_poll_at=moment.isoformat(),
                    backoff_until=(moment + wait).isoformat(),
                )
                return ScanResult(status)
            if settle_only:
                _LAST_SETTLE[person.id] = moment
                own = {email, *await client.send_as_addresses()}
                return ScanResult("off", closed=await settle_sends(person, client, now=moment, own=own))
            try:
                result = await _scan(person, client, watch, moment)
            except GmailAuthError:
                _update_watch(
                    person.id, status="needs_reconnect", last_poll_at=moment.isoformat(),
                    backoff_until=(moment + AUTH_RECHECK).isoformat(),
                )
                return ScanResult("needs_reconnect")
            except GmailRateLimited:
                failures = watch.failures + 1
                _update_watch(
                    person.id, status="rate_limited", failures=failures, last_poll_at=moment.isoformat(),
                    backoff_until=(moment + _backoff(failures)).isoformat(),
                )
                return ScanResult("rate_limited")
            except GmailError:
                logger.warning("delegation.inbox: scan failed (gmail)")
                failures = watch.failures + 1
                _update_watch(
                    person.id, status="error", failures=failures, last_poll_at=moment.isoformat(),
                    backoff_until=(moment + _backoff(failures)).isoformat(),
                )
                return ScanResult("error")
            _update_watch(
                person.id, status=result.status, failures=0, backoff_until=None,
                last_poll_at=moment.isoformat(),
            )
            _audit("delegation_inbox_scanned", f"Checked person {person.id}'s inbox", {
                "person_id": person.id, **result.counts(),
            })
            logger.info("delegation.inbox: scan %s", result.counts())
            return result
    except Exception:
        logger.exception("delegation.inbox: scan crashed")
        try:
            failures = watch.failures + 1
            _update_watch(
                person.id, status="error", failures=failures, last_poll_at=moment.isoformat(),
                backoff_until=(moment + _backoff(failures)).isoformat(),
            )
        except Exception:
            logger.warning("delegation.inbox: couldn't record the crash", exc_info=True)
        return ScanResult("error")
    finally:
        _SCANNING.discard(person.id)


# When each added mailbox (``delegation.mailboxes``) is next looked at, and
# how many checks in a row failed: keyed by (person id, mailbox address).
# The first mailbox's are its switch's row; these restart with the process,
# which only means one early check.
_MAILBOX_NEXT: dict[tuple[int, str], datetime] = {}
_MAILBOX_FAILURES: dict[tuple[int, str], int] = {}


def _mailbox_due(person_id: int, address: str, now: datetime) -> bool:
    next_at = _MAILBOX_NEXT.get((person_id, address))
    return next_at is None or next_at <= now


def _flagged(person_id: int) -> set[str]:
    """Every added mailbox address ``_mailboxes_due`` could flag for
    ``person_id``: its checking rows and the keys on its unconfirmed sends,
    as stored, whether or not the mailbox can still be reached."""
    from openexecutive.memory.decision_ledger import STATUS_EXECUTING

    conn = _connect()
    try:
        rows = conn.execute(
            f"SELECT mailbox FROM {MAILBOXES_TABLE} WHERE person_id = ? AND checking = 1",  # noqa: S608
            (person_id,),
        ).fetchall()
    finally:
        conn.close()
    out = {str(row["mailbox"]) for row in rows}
    for card in open_cards(person_id):
        if card.status == STATUS_EXECUTING:
            address = gmail_key_mailbox(str(card_payload(card).get(mailboxes.CARD_KEY) or ""))
            if address:
                out.add(address)
    return out


def _rest(person_id: int, addresses: set[str], until: datetime) -> None:
    """Not due again before ``until``: a flagged mailbox with nothing that
    can be done waits the interval like one that was looked at."""
    for address in addresses:
        _MAILBOX_NEXT[(person_id, address)] = until


async def scan_mailboxes(person: Any, *, now: datetime | None = None) -> dict[str, str]:
    """Look at ``person``'s added mailboxes: each one with Check for replies
    on, when it is due, the way ``scan_person`` looks at their first; and,
    on or off, any send of theirs from one that Gmail never confirmed.
    Returns each looked-at mailbox's status by address. Never raises."""
    from openexecutive.audit import rows_for_person
    from openexecutive.delegation.settings import can_delegate, is_enabled

    moment = now or datetime.now(UTC)
    looked: dict[str, str] = {}
    if person is None or person.id is None or person.id in _SCANNING:
        return looked
    try:
        boxes = [box for box in mailboxes.list_for(person.id, person.email) if not box.first]
        sending = {mailboxes.key_of(person.email, card_payload(c)) for c in unsettled_sends(person.id)}
        work = [
            (box, box.checking) for box in boxes
            if _mailbox_due(person.id, box.address, moment) and (box.checking or box.key in sending)
        ]
        # Flagged but gone from their list (removed, or their email changed):
        # rests the interval, so it isn't flagged again on every tick.
        idle = {a for a in _flagged(person.id) if _mailbox_due(person.id, a, moment)}
        _rest(person.id, idle - {box.address for box, _ in work}, moment + _interval())
        if not work:
            return looked
        if not can_delegate(person) or not is_enabled(person.id) or _client_slot_active():
            paused = "client_slot" if can_delegate(person) and is_enabled(person.id) else "act_as_me_off"
            for box, checking in work:
                if checking:
                    mailboxes.record_status(person.id, box.address, paused)
                _MAILBOX_NEXT[(person.id, box.address)] = moment + _interval()
            return looked
    except Exception:
        logger.exception("delegation.inbox: couldn't start a mailbox scan")
        return looked
    _SCANNING.add(person.id)
    try:
        with rows_for_person(person.id):
            for box, checking in work:
                looked[box.address] = await _scan_mailbox(person, box, checking=checking, now=moment)
    finally:
        _SCANNING.discard(person.id)
    return looked


async def _scan_mailbox(person: Any, box: Any, *, checking: bool, now: datetime) -> str:
    """One added mailbox: scanned (``checking``) or only its unconfirmed
    sends followed through. Records its status and when it is next due."""
    from openexecutive.delegation.gmail import (
        GmailAuthError,
        GmailError,
        GmailRateLimited,
        gmail_for,
        gmail_status,
    )

    slot = (person.id, box.address)
    email = (person.email or "").strip().lower()
    status = "ok"
    wait = _interval()
    try:
        client = gmail_for(box.key)
        reached = await gmail_status(box.key, gmail=client)
        if reached != "connected":
            status = reached
            if reached == "error":
                _MAILBOX_FAILURES[slot] = _MAILBOX_FAILURES.get(slot, 0) + 1
                wait = _backoff(_MAILBOX_FAILURES[slot])
            else:
                wait = AUTH_RECHECK
        else:
            own = {email, *mailboxes.own_addresses(email), *await client.send_as_addresses()}
            if checking:
                watch = replace(get_watch(person.id), enabled=True, watch_since=box.watch_since)
                result = await _scan(person, client, watch, now)
                status = result.status
                _audit("delegation_inbox_scanned", f"Checked one of person {person.id}'s mailboxes", {
                    "person_id": person.id, "mailbox_id": box.id, **result.counts(),
                })
            else:
                await settle_sends(person, client, now=now, own=own)
            _MAILBOX_FAILURES.pop(slot, None)
    except GmailAuthError:
        status, wait = "needs_reconnect", AUTH_RECHECK
    except (GmailRateLimited, GmailError) as exc:
        status = "rate_limited" if isinstance(exc, GmailRateLimited) else "error"
        _MAILBOX_FAILURES[slot] = _MAILBOX_FAILURES.get(slot, 0) + 1
        wait = _backoff(_MAILBOX_FAILURES[slot])
    except Exception:
        logger.exception("delegation.inbox: a mailbox scan crashed")
        status = "error"
        _MAILBOX_FAILURES[slot] = _MAILBOX_FAILURES.get(slot, 0) + 1
        wait = _backoff(_MAILBOX_FAILURES[slot])
    _MAILBOX_NEXT[slot] = now + wait
    if checking:
        try:
            mailboxes.record_status(person.id, box.address, status)
        except Exception:
            logger.warning("delegation.inbox: couldn't record a mailbox's status", exc_info=True)
    return status


def _interval() -> timedelta:
    from openexecutive.config import get_settings

    return timedelta(minutes=get_settings().delegation_inbox_poll_minutes)


def _count_retry(result: ScanResult, outcome: str) -> None:
    if outcome == FAILED:
        result.failed += 1
    else:
        result.deferred += 1


async def _scan(person: Any, client: Any, watch: InboxWatch, now: datetime) -> ScanResult:
    from openexecutive.config import get_settings
    from openexecutive.delegation.gmail import GmailError, GmailNotFound

    email = (person.email or "").strip().lower()
    own = {email, *mailboxes.own_addresses(email), *await client.send_as_addresses()}
    exec_address = (get_settings().exec_email_address or "").strip().lower()
    from openexecutive.delegation import invites

    added = bool(gmail_key_mailbox(mailboxes.client_key(client, email)))

    result = ScanResult("ok")
    result.closed = await reconcile(person, client, now=now, own=own)
    if not added:
        result.closed += invites.reconcile(person.id, now=now)
    cards = open_cards(person.id)
    if len(cards) >= OPEN_CARDS_MAX:
        result.status = "backlog_full"
        return result

    # Every thread of an open card's conversation, those that joined it too.
    carded = card_threads(cards) | invites.carded_threads(person.id)
    since = _parse(watch.watch_since) or now
    listed = await client.inbox_message_ids(after=since, max_results=SCAN_LIST)
    # The newest message of each thread that still needs a look, newest
    # first. Settled threads are passed over before the cap, so a burst of
    # mail, or a pause (a limit, a full backlog, a back-off), never hides
    # older threads for good.
    candidates: list[tuple[str, str]] = []
    seen: set[str] = set()
    for message_id, thread_id in listed:
        if thread_id in seen:
            continue
        seen.add(thread_id)
        if thread_id in carded:
            result.deferred += 1  # not recorded: looked at again once that card is settled
            continue
        if _recorded(person.id, message_id):
            continue
        candidates.append((message_id, thread_id))
        if len(candidates) >= SCAN_THREADS:
            break
    # Looked at oldest first: an earlier email has its card before a
    # follow-up from the same sender is read, so the follow-up can join it.
    for message_id, thread_id in reversed(candidates):
        if result.drafted >= DRAFTS_PER_SCAN:
            break
        if len(cards) + result.drafted >= OPEN_CARDS_MAX:
            result.status = "backlog_full"
            break
        try:
            stop = await _consider(person, client, message_id, thread_id, own, exec_address, since, now, result)
        except GmailNotFound:
            # The thread went between the listing and the read.
            if _record_ids(person.id, message_id, thread_id, SKIPPED, "thread_gone", now=now):
                result.skipped += 1
            continue
        except GmailError:
            raise  # Gmail itself is failing: the whole scan backs off
        except Exception as exc:
            # One message's trouble never holds up the rest: it is tried again
            # on later scans, and given up on after MAX_ATTEMPTS.
            logger.warning("delegation.inbox: a message failed (%s)", type(exc).__name__)
            _count_retry(result, _retry_later(person.id, message_id, "error", thread_id=thread_id))
            continue
        if stop:
            break
    if not added and result.status == "ok" and len(cards) + result.drafted < OPEN_CARDS_MAX:
        # Handle it for me's follow-ups to the person's own unanswered email
        # (their first mailbox's, for now).
        from openexecutive.delegation import follow_ups

        try:
            await follow_ups.look(person, client, own=own, exec_address=exec_address, now=now, result=result)
        except GmailError:
            raise  # Gmail itself is failing: the whole scan backs off
        except Exception as exc:
            logger.warning("delegation.inbox: looking for follow-ups failed (%s)", type(exc).__name__)
    return result


async def answer_thread(person: Any, client: Any, thread_id: str, *, now: datetime) -> str:
    """Answer the newest message in ``thread_id`` the way a scan would
    (``_consider``): written in their voice, sent on its own when Handle it
    for me's rules allow, otherwise a card for the person. For a workflow
    step (``delegation.workflow_reply``). Returns what happened: ``sent``,
    ``card``, ``not_needed``, ``skipped``, ``theirs_last`` (nothing to
    answer), ``backlog_full``, ``busy`` or ``not_now`` (too new, already
    looked at, or a limit). Raises a Gmail error as a scan does."""
    from openexecutive.audit import rows_for_person
    from openexecutive.config import get_settings

    if person.id in _SCANNING or _client_slot_active():
        return "busy"
    # Taken like a scan: the daily and per-thread counts Handle it for me
    # checks are check-then-act, so one person's answers go one at a time,
    # and every row it writes is theirs alone, as a scan's are.
    _SCANNING.add(person.id)
    try:
        with rows_for_person(person.id):
            return await _answer(person, client, thread_id, now=now, exec_address=(
                get_settings().exec_email_address or ""
            ).strip().lower())
    finally:
        _SCANNING.discard(person.id)


async def _answer(person: Any, client: Any, thread_id: str, *, now: datetime, exec_address: str) -> str:
    email = (person.email or "").strip().lower()
    own = {email, *(a.strip().lower() for a in await client.send_as_addresses())}
    if len(open_cards(person.id)) >= OPEN_CARDS_MAX:
        return "backlog_full"
    thread = await client.get_thread(thread_id)
    shown = [m for m in thread.messages if "DRAFT" not in m.labels]
    if not shown or shown[-1].from_addr in own:
        return "theirs_last"
    result = ScanResult("ok")
    # Only staleness bounds it: the step named this thread, whenever the
    # watcher started watching (if it does at all).
    await _consider(person, client, shown[-1].id, thread.id, own, exec_address, now - STALE, now, result)
    if result.handled:
        return "sent"
    if result.drafted:
        return "card"
    if result.not_needed:
        return "not_needed"
    if result.skipped:
        return "skipped"
    return "not_now"


async def _consider(
    person: Any, client: Any, message_id: str, thread_id: str, own: set[str], exec_address: str,
    since: datetime, now: datetime, result: ScanResult,
) -> bool:
    """Handle one message. True when the rest of the scan should stop.
    Once claimed, a message is finished or left for a later scan
    (``_retry_later``); a Gmail failure is raised for the scan to back off."""
    from openexecutive.delegation import invites
    from openexecutive.delegation.inbox_classifier import (
        addressing,
        classify,
        open_email_text,
        their_last_words,
        wants_draft,
    )

    thread = await client.get_thread(thread_id)
    message = next((m for m in thread.messages if m.id == message_id), None)
    if message is None:
        return False
    received = _parse(message.received_at)
    if received is not None and now - received < GRACE:
        return False  # not yet: mail they answer straight away never gets a card
    if message.calendar_invite and gmail_key_mailbox(mailboxes.client_key(client, person.email)):
        # A meeting invite in an added mailbox: answered from its calendar
        # once those are read; for now it is left for them.
        if _claim(person.id, message, relation="", outcome=SKIPPED, reason="invite_added_mailbox", now=now):
            result.skipped += 1
        return False
    if message.calendar_invite and invites.watching(person.id):
        # A meeting invite: a card to accept or decline it (Read my calendar on).
        reason = invites.skip_reason(message, own=own, exec_address=exec_address, watch_since=since, now=now)
        if reason is not None:
            if _claim(person.id, message, relation="", outcome=SKIPPED, reason=reason, now=now):
                result.skipped += 1
            return False
        await invites.consider(person, client, message, thread, now=now, result=result)
        return False
    reason = skip_reason(message, thread, own=own, exec_address=exec_address, watch_since=since, now=now)
    if reason is not None:
        if _claim(person.id, message, relation="", outcome=SKIPPED, reason=reason, now=now):
            result.skipped += 1
            _note_mail(person.id, message, relation="", reason=reason)
        return False
    known_as = await relation_of(message.from_addr, client, contacts=bool(person.is_principal))
    relation = handling_relation(known_as, message)
    if not _claim(person.id, message, relation=relation, outcome=PROCESSING, now=now):
        return False
    _note_mail(person.id, message, relation=relation)
    asked = addressing(message, name=person.full_name or "", own=own, exec_address=exec_address)
    waiting = open_card_from(person.id, message)
    verdict = await classify(
        message, relation=relation, addressed=asked, earlier=their_last_words(thread, message, own),
        open_email=open_email_text(card_payload(waiting)) if waiting is not None else "",
    )
    _set_outcome(person.id, message.id, PROCESSING, classified=1)
    if verdict is None:
        # The call failed or answered nonsense: that may pass.
        _count_retry(result, _retry_later(person.id, message.id, "classify_failed"))
        return False
    if waiting is not None and verdict.continues_open:
        # The same ask as their email already waiting: it goes on that card.
        await join_card(person, client, waiting, message, thread, own=own, now=now)
        return False
    if not wants_draft(verdict, relation, asked):
        reason = verdict.kind if not wants_draft(verdict, relation) else "asks_someone_else"
        _set_outcome(person.id, message.id, NOT_NEEDED, reason=reason)
        result.not_needed += 1
        return False
    return await _draft_card(
        person, client, message, thread, relation=relation, known_as=known_as, verdict=verdict,
        own=own, exec_address=exec_address, now=now, result=result,
    )


def open_card_from(person_id: int, message: Any) -> Any | None:
    """The person's newest open reply card for an earlier email from the
    sender of ``message``, on another thread: what a new email of theirs may
    continue. Only when the mailbox proved the sender, on this email and on
    the card's, since anyone can write a From: line."""
    from openexecutive.delegation import card_work
    from openexecutive.memory.decision_ledger import STATUS_PROPOSED

    sender = (getattr(message, "from_addr", "") or "").strip().lower()
    if not sender or not getattr(message, "sender_authenticated", False):
        return None
    found = [
        c for c in open_cards(person_id)
        if c.status == STATUS_PROPOSED
        and str(card_payload(c).get("from_email") or "").strip().lower() == sender
        and card_payload(c).get("sender_verified") is True
        and card_payload(c).get("source") != FOLLOW_UP_SOURCE
        and message.thread_id not in card_work.threads(card_payload(c))
        # Each joined thread is read on every scan: a card that holds
        # MAX_JOINED of them takes no more, and the next email gets its own.
        and len(card_work.threads(card_payload(c))) <= card_work.MAX_JOINED
    ]
    return max(found, key=lambda c: str(c.created_at or ""), default=None)


async def join_card(
    person: Any, client: Any, card: Any, message: Any, thread: Any, *, own: set[str], now: datetime,
) -> bool:
    """Put ``message`` (claimed, ``PROCESSING``) on ``card``, the open card
    for the same sender's earlier email it continues: its thread joins the
    card's conversation (``card_work.JOINED_KEY``: the scan passes it over,
    Gmail is watched on it, the work reads it and may attach its files), the
    email shows on the card as newer mail, and the reply is brought up to
    date with it, by the Executive's work when the card's email asked for
    some, else by a rewrite (``answers.catch_up``). False when the card went
    meanwhile (the message waits for a later scan). Raises only before the
    email is on the card, so the scan tries it again later."""
    from openexecutive.delegation import answers, card_work
    from openexecutive.memory.decision_ledger import (
        STATUS_PROPOSED,
        get_decision_instance,
        update_open_payload,
    )

    joined: dict[str, Any] | None = None
    for _ in range(3):
        fresh = get_decision_instance(card.id)
        if fresh is None or fresh.status != STATUS_PROPOSED:
            break
        payload = card_payload(fresh)
        threads = [t for t in card_work.threads(payload)[1:] if t != thread.id] + [thread.id]
        since = payload.get(card_work.JOINED_AT_KEY)
        since = {**since} if isinstance(since, dict) else {}
        since[thread.id] = str(message.received_at or "")
        changed = {
            **payload, card_work.JOINED_KEY: threads,
            card_work.JOINED_AT_KEY: {t: since.get(t, "") for t in threads},
        }
        if update_open_payload(card.id, changed, expected_json=fresh.proposed_payload_json):
            joined = changed
            break
    if joined is None:
        _retry_later(person.id, message.id, "card_gone", count=False)
        return False
    _set_outcome(person.id, message.id, DRAFTED, decision_id=card.id)
    _note_mail(person.id, message, relation=str(joined.get("relation") or ""), card_id=card.id)
    _audit("delegation_reply_joined", f"Put a newer email on person {person.id}'s reply card", {
        "person_id": person.id, "decision_id": card.id, "thread_id": thread.id,
    })
    try:
        working = card_work.running(card.id) or joined.get(card_work.WORK_KEY) == card_work.DONE
        if working or card_work.wanted(joined):
            # The work reads every email of the card: it starts again with
            # this one (a run going now stops and its steps stay on the card).
            await asyncio.to_thread(answers.add_news, card.id, [message])
            if not await card_work.redirect(person, card.id, "", gmail=client):
                # The run going now didn't let go: the card says it moved on.
                _add_flag(person.id, str(joined.get("message_id") or ""), "thread_moved_on")
        else:
            fresh = get_decision_instance(card.id)
            if fresh is None:
                return True
            # Everything the card hasn't caught up with goes with it, so its
            # one caught-up mark never passes mail on another of its threads.
            payload = card_payload(fresh)
            own_thread = await client.get_thread(str(payload.get("thread_id") or ""))
            later, _ = await newer_on_card(client, own_thread, payload, own=own, now=now)
            pending = [m for m in later if m.id != message.id and not ("SENT" in m.labels and m.from_addr in own)]
            if not await answers.catch_up(person, fresh, payload, [*pending, message], gmail=client, now=now):
                _add_flag(person.id, str(joined.get("message_id") or ""), "thread_moved_on")
        return True
    except Exception:
        # The email is on the card but the reply isn't up to date with it:
        # the card says so, so Send asks first.
        logger.warning("delegation.inbox: couldn't put a newer email on its card", exc_info=True)
        _add_flag(person.id, str(joined.get("message_id") or ""), "thread_moved_on")
        return False


async def _draft_card(
    person: Any, client: Any, message: Any, thread: Any, *, relation: str, known_as: str, verdict: Any,
    own: set[str], exec_address: str, now: datetime, result: ScanResult, asked: bool = False,
) -> bool:
    """Write the reply to ``message`` (already claimed, ``PROCESSING``) and
    put it on a card; under Handle it for me it may go on its own, unless
    the person ``asked`` for it (from Home). Never stops the scan: False."""
    from openexecutive.delegation import card_drafts, drafts, handle_it, injection_check
    from openexecutive.delegation import disclosure as ai_disclosure
    from openexecutive.delegation.ghostwriter import ComposeError
    from openexecutive.delegation.gmail import DraftSpec, GmailError

    email = (person.email or "").strip().lower()
    try:
        reply = await compose_reply(person, message, thread, relation=relation, own=own, mailbox=client)
    except ComposeError:
        reply = "compose_failed"
    except Exception as exc:
        logger.warning("delegation.inbox: writing a reply failed (%s)", type(exc).__name__)
        reply = "compose_error"
    if isinstance(reply, str):
        if reply in ("compose_failed", "compose_error"):
            _count_retry(result, _retry_later(person.id, message.id, reply))
        else:
            _set_outcome(person.id, message.id, FAILED, reason=reply)
            result.failed += 1
        return False
    # Handle it for me: plain code decides whether this reply may go on
    # its own. The two model calls above have no tools, so the email's
    # text can only change their answers, never this.
    # Asked for from Home, it is always a card for them to look at.
    on_its_own_allowed = handle_it.get(person.id).enabled and not asked
    held = handle_it.refusal(
        person.id, message, thread, reply, verdict, relation=relation, own=own,
        exec_address=exec_address, now=now,
    ) if on_its_own_allowed else "level"
    if held is None and await injection_check.held_back(message, relation=relation):
        # One more look, only ever holding back: an email that tries to
        # steer an assistant waits for the person.
        held = injection_check.REASON
    # The AI line, by the person's own switch for this kind of send: in
    # the words themselves, so card, draft and what goes all match.
    reply.body = ai_disclosure.sign(person.id, reply.body, on_its_own=held is None)
    names = (person.full_name or "").split()
    # Write from the address the mail went to: one of their send-as
    # addresses rather than the primary when only that one was used.
    addressed = [*message.to, *message.cc]
    alias = None if email in addressed else next((a for a in addressed if a in own), None)
    spec = DraftSpec(
        to=reply.to,
        cc=reply.cc,
        subject=reply.subject,
        body=reply.body,
        thread_id=thread.id,
        in_reply_to=reply.in_reply_to,
        references=reply.references,
        from_name=" ".join(names),
        from_addr=alias,
    )
    try:
        # In their Drafts too, or on the card alone (card_drafts).
        draft = await card_drafts.save(person.id, client, spec)
    except GmailError:
        _retry_later(person.id, message.id, "draft_failed")
        raise
    key = draft.draft_id or card_drafts.card_key(message.id)
    _set_outcome(person.id, message.id, PROCESSING, draft_id=key)
    try:
        drafts.record(
            person.id, source=drafts.SOURCE_INBOX, thread_id=thread.id,
            draft_id=key, message_id=draft.message_id, now=now,
        )
    except Exception:
        logger.warning("delegation.inbox: couldn't record the draft", exc_info=True)
    try:
        decision_id = _create_card(
            person, message, thread, reply, draft, relation=known_as, handled_as=relation, verdict=verdict,
            on_its_own=held is None, handle_it_reason=held if on_its_own_allowed else None,
            kept=((None if draft.draft_id else card_drafts.card_fields(spec, key)) or {})
            | mailboxes.card_field(client, person.email),
        )
    except Exception as exc:
        logger.warning("delegation.inbox: couldn't make the card (%s)", type(exc).__name__)
        # Take the draft back, so a later scan starts over rather than
        # leaving a draft with no card (which would also mute its thread).
        try:
            taken_back = await client.delete_draft(draft.draft_id) if draft.draft_id else True
        except GmailError:
            taken_back = False
        if taken_back:
            _count_retry(result, _retry_later(person.id, message.id, "card_failed"))
        else:
            _set_outcome(person.id, message.id, FAILED, reason="card_failed")
            result.failed += 1
        return False
    _set_outcome(person.id, message.id, DRAFTED, decision_id=decision_id)
    result.drafted += 1
    _audit("delegation_reply_drafted", f"Drafted a reply as person {person.id} for review", {
        "person_id": person.id,
        "thread_id": thread.id,
        "draft_id": draft.draft_id,
        "in_mailbox": bool(draft.draft_id),
        "decision_id": decision_id,
        "relation": relation,
        "kind": verdict.kind,
        "flags": reply.flags,
        **({"handle_it": held or "send"} if on_its_own_allowed else {}),
    })
    from openexecutive.delegation import card_work

    # It asks for something the reply only put off: the Executive does what
    # it can first, and the reply goes (or waits) once that is on the card.
    if decision_id is not None and card_work.wanted({"open_questions": reply.open_questions}) and card_work.start(
        person, decision_id, gmail=client,
    ):
        return False
    if held is None and decision_id is not None:
        await _send_on_its_own(person, client, decision_id, result, now=now)
    return False


# Why Home's Reply couldn't make a card, by code.
ASK_REFUSALS: dict[str, str] = {
    "not_found": "That email isn't in your mailbox any more.",
    "theirs_last": "You wrote last in that conversation.",
    "backlog_full": "Too many replies are waiting for you. Send or dismiss some first.",
    "busy": "I'm already working on that one. Try again in a minute.",
    "not_now": "I couldn't write that reply just now. Try again in a minute.",
}


def _row_for(person_id: int, message_id: str, db_path: Path | None = None) -> dict[str, Any] | None:
    conn = _connect(db_path)
    try:
        row = conn.execute(
            f"SELECT outcome, decision_id FROM {INBOX_MESSAGES_TABLE} "  # noqa: S608 — constant table name
            "WHERE person_id = ? AND message_id = ?",
            (person_id, message_id),
        ).fetchone()
    finally:
        conn.close()
    return dict(row) if row else None


async def draft_on_request(
    person: Any, thread_id: str, message_id: str, *, gmail: Any = None, now: datetime | None = None
) -> int | str:
    """A reply card for one email in ``person``'s own inbox, because they
    asked for one (Home's Reply), whatever the watcher judged of it. The
    open card already on its conversation when there is one (the watcher
    brings its draft up to date with newer mail), else a new card, always
    left for them: never sent on its own. Returns the card's decision id, or
    a code from ``ASK_REFUSALS``. A Gmail failure is raised."""
    from openexecutive.config import get_settings
    from openexecutive.delegation.gmail import GmailNotFound, gmail_for
    from openexecutive.delegation.inbox_classifier import Verdict

    now = now or datetime.now(UTC)
    person_id = int(person.id)
    email = (person.email or "").strip().lower()
    cards = open_cards(person_id)
    on_thread = card_on_thread(cards, thread_id)
    if on_thread is not None:
        return int(on_thread.id)
    client = gmail if gmail is not None else gmail_for(email)
    try:
        thread = await client.get_thread(thread_id)
    except GmailNotFound:
        return "not_found"
    own = {email, *(a.strip().lower() for a in await client.send_as_addresses())}
    shown = [m for m in thread.messages if "DRAFT" not in m.labels]
    message = next((m for m in shown if m.id == message_id), None)
    if message is None:
        return "not_found"
    if shown[-1].from_addr.strip().lower() in own:
        return "theirs_last"
    exec_address = (get_settings().exec_email_address or "").strip().lower()
    known_as = await relation_of(message.from_addr, client, contacts=bool(person.is_principal))
    relation = handling_relation(known_as, message)
    row = _row_for(person_id, message_id)
    if row is not None and row["outcome"] == PROCESSING:
        return "busy"
    if row is None:
        if not _claim(person_id, message, relation=relation, outcome=PROCESSING, now=now):
            return "busy"
        _note_mail(person_id, message, relation=relation)
    else:
        _set_outcome(person_id, message_id, PROCESSING, reason="asked")
    # They asked: the reply is theirs to write, so no verdict is needed.
    verdict = Verdict(needs_reply=True, kind="request", confidence=1.0, asked_of_them=True)
    result = ScanResult("ok")
    try:
        await _draft_card(
            person, client, message, thread, relation=relation, known_as=known_as, verdict=verdict,
            own=own, exec_address=exec_address, now=now, result=result, asked=True,
        )
    except Exception:
        # Never left PROCESSING (every later Reply would say "busy"): it
        # goes back to the watcher for a later scan, as a scan's failure does.
        left = _row_for(person_id, message_id)
        if left is not None and left["outcome"] == PROCESSING:
            _retry_later(person_id, message_id, "error")
        raise
    if result.drafted:
        done = _row_for(person_id, message_id)
        if done is not None and isinstance(done["decision_id"], int):
            return int(done["decision_id"])
    return "not_now"

async def _send_on_its_own(person: Any, client: Any, decision_id: int, result: ScanResult, *, now: datetime) -> None:
    """Send the reply on card ``decision_id`` under Handle it for me. A
    refusal hands the card back to the person as an ordinary card that says
    why; a send Gmail didn't confirm stays ``executing`` for the reconciler."""
    from openexecutive.delegation.reply_send import SendRefused, send_on_its_own
    from openexecutive.memory.decision_ledger import get_decision_instance

    card = get_decision_instance(decision_id)
    if card is None:
        return
    try:
        await send_on_its_own(card, gmail=client, now=now)
    except SendRefused as refused:
        logger.info("delegation.inbox: left a reply for the person (%s)", refused.code)
        _hand_back(card, "signing_off" if refused.code == "caller_signing_required" else refused.code)
        return
    except Exception as exc:
        logger.warning("delegation.inbox: sending on its own failed (%s)", type(exc).__name__)
        _hand_back(card, None)
        return
    result.handled += 1


def _hand_back(card: Any, reason: str | None) -> None:
    """The card waits for the person after all: ``propose``, with the reason
    when Handle it for me has words for it. A card already claimed, sent or
    closed is left as it is."""
    from openexecutive.delegation import handle_it
    from openexecutive.memory.decision_ledger import hand_back

    payload = card_payload(card)
    if reason in handle_it.REASONS:
        payload["handle_it_reason"] = reason
    try:
        hand_back(card.id, payload)
    except Exception:
        logger.exception("delegation.inbox: handing a reply back failed")


def _create_card(
    person: Any, message: Any, thread: Any, reply: Reply, draft: Any, *, relation: str, handled_as: str,
    verdict: Any, on_its_own: bool = False, handle_it_reason: str | None = None, source: str | None = None,
    kept: dict[str, Any] | None = None,
) -> int | None:
    """The card for this reply, made once per message (its idempotency key):
    a second call for the same message finds the open one the first made, a
    card dismissed or lapsed under that key doesn't stop a new one, and one
    sent or settled in the mailbox means None (``invites.create_once``). A card Handle it for me
    will send is ``auto_execute``; every other is ``propose``."""
    from openexecutive.delegation.invites import create_once

    return create_once(
        DECISION_CLASS,
        f"{DECISION_CLASS}:{person.id}:{message.id}",
        _card_payload(
            person, message, thread, reply, draft, relation=relation, handled_as=handled_as, verdict=verdict,
            handle_it_reason=handle_it_reason, source=source,
        ) | (kept or {}),
        approver_person_id=person.id,
        gate_mode="auto_execute" if on_its_own else "propose",
        confidence=verdict.confidence,
    )


# --------------------------------------------------------------------------- #
# Settling cards Gmail already settled
# --------------------------------------------------------------------------- #


# Cards being sent right now in this process (delegation.reply_send adds a
# card before claiming it and removes it once the send is settled): the
# reconciler leaves them alone.
SENDING: set[int] = set()


# When a person's unconfirmed sends were last followed through with their
# switch off (the switch's own row records only scans it was on for).
_LAST_SETTLE: dict[int, datetime] = {}


def unsettled_sends(person_id: int) -> list[Any]:
    """``person_id``'s cards left ``executing`` by a send nobody is still
    waiting on in this process: Gmail never confirmed it."""
    from openexecutive.memory.decision_ledger import STATUS_EXECUTING

    return [c for c in open_cards(person_id) if c.status == STATUS_EXECUTING and c.id not in SENDING]


async def settle_sends(person: Any, client: Any, *, now: datetime, own: set[str]) -> int:
    """Follow through every unconfirmed send of ``person``'s; how many settled."""
    settled = 0
    for card in unsettled_sends(person.id):
        payload = card_payload(card)
        if mailboxes.from_mailbox(payload, client, person.email):
            settled += await _settle_unconfirmed_send(person, client, card, payload, own=own, now=now)
    return settled


def later_messages(thread: Any, payload: dict[str, Any], *, now: datetime) -> list[Any]:
    """The thread's messages after the one a card answers (drafts left out),
    or after the newest its draft was brought up to date with
    (``answers.catch_up``). On a thread that joined the card
    (``card_work.JOINED_AT_KEY``), only after the email that joined it:
    what came before (other people's mail, their own) isn't this card's."""
    from openexecutive.delegation.answers import CAUGHT_UP_KEY
    from openexecutive.delegation.card_work import JOINED_AT_KEY

    joined_at = payload.get(JOINED_AT_KEY)
    joined_at = joined_at if isinstance(joined_at, dict) else {}
    marks = [_parse(str(payload.get(key) or "")) for key in ("received_at", CAUGHT_UP_KEY)]
    if thread.id != str(payload.get("thread_id") or ""):
        # A joined thread with no time recorded counts from now on.
        marks.append(_parse(str(joined_at.get(thread.id) or "")) or now)
    inbound_at = max((m for m in marks if m is not None), default=None)
    return [
        m for m in thread.messages
        if "DRAFT" not in m.labels and (inbound_at is None or ((_parse(m.received_at) or now) > inbound_at))
    ]


async def newer_on_card(
    client: Any, thread: Any, payload: dict[str, Any], *, own: set[str], now: datetime,
) -> tuple[list[Any], list[Any]]:
    """Mail newer than the card has caught up with, on its own thread and on
    every thread that joined it, and the person's own replies on its own
    thread. Only their reply there answers its ask (a "thanks, got it" to
    the email that joined it doesn't), so their mail on a joined thread is
    left out."""
    from openexecutive.delegation import card_work
    from openexecutive.delegation.gmail import GmailNotFound

    later = later_messages(thread, payload, now=now)
    sent_by_them = [m for m in later if "SENT" in m.labels and m.from_addr in own]
    for joined in card_work.threads(payload)[1:]:
        try:
            later += [
                m for m in later_messages(await client.get_thread(joined), payload, now=now)
                if not ("SENT" in m.labels and m.from_addr in own)
            ]
        except GmailNotFound:
            continue
    return later, sent_by_them


def _close_card(person_id: int, card_id: int, message_id: str, reason: str, outcome: str) -> bool:
    """Close a card Gmail settled (compare-and-set), unless it is being sent."""
    from openexecutive.memory.decision_ledger import close_externally

    if card_id in SENDING or not close_externally(card_id, reason=reason):
        return False
    _set_outcome(person_id, message_id, outcome, reason=reason)
    _audit("delegation_reply_closed", f"Closed a reply card for person {person_id}", {
        "person_id": person_id, "decision_id": card_id, "reason": reason,
    })
    return True


def close_mailbox_cards(person: Any, key: str) -> int:
    """Close ``person``'s open cards made from the mailbox ``key`` once it
    is gone from their list: nothing can settle or send them any more.
    Their drafts stay in that mailbox. Returns how many closed."""
    closed = 0
    for card in open_cards(person.id):
        payload = card_payload(card)
        if mailboxes.key_of(person.email, payload) != key:
            continue
        closed += int(_close_card(person.id, card.id, str(payload.get("message_id") or ""), "mailbox_removed", CLOSED))
    return closed


async def reconcile(person: Any, client: Any, *, now: datetime, own: set[str]) -> int:
    """Close the person's open cards that Gmail settled; returns how many."""
    from openexecutive.delegation.gmail import GmailError

    closed = 0
    for card in open_cards(person.id):
        if card.id in SENDING:
            continue  # the send path's, right now
        if not mailboxes.from_mailbox(card_payload(card), client, person.email):
            continue  # another of their mailboxes' card: settled against that one
        try:
            closed += await _reconcile_card(person, client, card, now=now, own=own)
        except GmailError:
            raise  # Gmail itself is failing: the scan backs off
        except Exception as exc:
            # One card's trouble never stops the rest.
            logger.warning("delegation.inbox: settling a card failed (%s)", type(exc).__name__)
    return closed


async def _reconcile_card(person: Any, client: Any, card: Any, *, now: datetime, own: set[str]) -> int:
    """Settle one open card against Gmail; 1 when it closed."""
    from openexecutive.delegation import card_drafts, drafts
    from openexecutive.delegation.gmail import GmailNotFound
    from openexecutive.memory.decision_ledger import STATUS_EXECUTING, STATUS_PROPOSED

    payload = card_payload(card)
    message_id = str(payload.get("message_id") or "")
    if card.status == STATUS_EXECUTING:
        return await _settle_unconfirmed_send(person, client, card, payload, own=own, now=now)
    if card.status != STATUS_PROPOSED:
        return 0
    created = _parse(card.created_at)
    if created is not None and now - created > CARD_TTL:
        return int(_close_card(person.id, card.id, message_id, "expired", EXPIRED))
    # A reply kept on its card alone has no draft to look for.
    card_only = card_drafts.is_card_only(payload)
    draft = None if card_only else await client.get_draft(str(payload.get("draft_id") or ""))
    try:
        thread = await client.get_thread(str(payload.get("thread_id") or ""))
    except GmailNotFound:
        return int(_close_card(person.id, card.id, message_id, "thread_gone", CLOSED))
    later, sent_by_them = await newer_on_card(client, thread, payload, own=own, now=now)
    if draft is None and not card_only:
        if not sent_by_them:
            return int(_close_card(person.id, card.id, message_id, "draft_deleted", CLOSED))
        if not _close_card(person.id, card.id, message_id, "sent_in_gmail", SENT):
            return 0
        drafts.mark_sent(person.id, str(payload.get("draft_id")), sent_by_them[-1].id)
        return 1
    if sent_by_them:
        return int(_close_card(person.id, card.id, message_id, "you_replied", CLOSED))
    if any(m.from_addr not in own and "SENT" not in m.labels for m in later):
        _note_later(person.id, card, payload, later, own)
        if payload.get("source") == FOLLOW_UP_SOURCE:
            # They answered: the follow-up isn't needed any more.
            closed = _close_card(person.id, card.id, message_id, "answered", CLOSED)
            if closed and draft is not None and draft.message.id == payload.get("draft_message_id"):
                # Nobody touched the draft: take it out of their Drafts too.
                try:
                    await client.delete_draft(draft.draft_id)
                except Exception:
                    logger.warning("delegation.inbox: couldn't delete an unneeded follow-up draft", exc_info=True)
            return int(closed)
        # Newer mail from them: the draft is brought up to date on its card,
        # and only warns at Send when it couldn't be.
        from openexecutive.delegation.answers import catch_up

        newer = [m for m in later if m.from_addr not in own and "SENT" not in m.labels]
        if not await catch_up(person, card, payload, newer, gmail=client, now=now):
            _add_flag(person.id, message_id, "thread_moved_on")
    return 0


async def _settle_unconfirmed_send(
    person: Any, client: Any, card: Any, payload: dict[str, Any], *, own: set[str], now: datetime
) -> int:
    """A card left ``executing`` by a send whose outcome was unclear (a
    timeout, a 5xx, a crash mid-send). Their reply in the thread means it was
    sent. Anything else is judged only once two scans in a row see the same
    (Gmail can take a moment to settle a send, and to show the sent message):
    the draft still there and nothing sent means it was not sent, and the
    card goes back for the person to try again (Gmail deletes a draft it
    sends); the draft gone and nothing sent means it was deleted in Gmail.
    Never sends anything itself."""
    from openexecutive.delegation import drafts, handle_it
    from openexecutive.delegation.gmail import GmailNotFound
    from openexecutive.memory.decision_ledger import (
        STATUS_APPROVED_UNCHANGED,
        STATUS_APPROVED_WITH_EDIT,
        STATUS_EXECUTED,
        finish_execution,
        release_claim,
    )

    message_id = str(payload.get("message_id") or "")
    draft_id = str(payload.get("draft_id") or "")
    if not draft_id:
        return 0  # never sent: a card is claimed only once its draft exists
    draft = await client.get_draft(draft_id)
    try:
        thread = await client.get_thread(str(payload.get("thread_id") or ""))
    except GmailNotFound:
        thread = None
    if card.id in SENDING:
        return 0
    later = later_messages(thread, payload, now=now) if thread is not None else []
    sent = [m for m in later if "SENT" in m.labels and m.from_addr in own]
    flags = ledger_flags(person.id, [message_id]).get(message_id, [])
    if not sent:
        if "unconfirmed_seen" not in flags:
            _add_flag(person.id, message_id, "unconfirmed_seen")
            return 0
        if draft is None:
            return int(_close_card(person.id, card.id, message_id, "draft_deleted", CLOSED))
        if release_claim(card.id):
            _remove_flag(person.id, message_id, "unconfirmed_seen")
            _add_flag(person.id, message_id, "send_failed")
        return 0
    edited = "edited_in_gmail" in flags
    on_its_own = getattr(card, "gate_mode", "") == "auto_execute" and card.resolver_person_id is None
    if on_its_own:
        status = STATUS_EXECUTED
    else:
        status = STATUS_APPROVED_WITH_EDIT if edited else STATUS_APPROVED_UNCHANGED
    if not finish_execution(
        card.id, status, final_payload={
            "sent_message_id": sent[-1].id, "confirmed_later": True,
            **({"on_its_own": True} if on_its_own else {}),
        },
        external_event_id=sent[-1].id or None,
    ):
        return 0
    if on_its_own:
        # Before the rest of the bookkeeping, and on its own: the limits
        # count these rows, and the card is already finished.
        try:
            handle_it.record_handled(
                person.id, str(payload.get("thread_id") or ""), card.id, sent[-1].id or None, now=now,
            )
        except Exception:
            logger.exception("delegation.inbox: recording a reply sent on its own failed")
    _set_outcome(person.id, message_id, SENT, reason="handled" if on_its_own else "sent")
    drafts.mark_sent(person.id, draft_id, sent[-1].id)
    _audit("delegation_reply_sent", f"Sent a reply as person {person.id}", {
        "person_id": person.id, "decision_id": card.id, "thread_id": str(payload.get("thread_id") or ""),
        "sent_message_id": sent[-1].id, "edited": edited, "confirmed_later": True,
    })
    return 1


# --------------------------------------------------------------------------- #
# The scheduler hook
# --------------------------------------------------------------------------- #


def _due(now: datetime) -> list[int]:
    """People whose switch is on and whose next check is due, and people
    with a send Gmail never confirmed, followed through even with the
    switch off."""
    from openexecutive.config import get_settings
    from openexecutive.memory.decision_ledger import STATUS_EXECUTING, list_instances

    interval = timedelta(minutes=get_settings().delegation_inbox_poll_minutes)
    try:
        conn = _connect()
        try:
            rows = conn.execute(
                f"SELECT person_id, last_poll_at, backoff_until FROM {INBOX_WATCH_TABLE} "  # noqa: S608
                "WHERE enabled = 1"
            ).fetchall()
        finally:
            conn.close()
    except Exception:
        logger.warning("delegation.inbox: couldn't read who to check", exc_info=True)
        return []
    due: list[int] = []
    for row in rows:
        last = _parse(row["last_poll_at"])
        backoff = _parse(row["backoff_until"])
        if backoff is not None and backoff > now:
            continue
        if last is None or now - last >= interval:
            due.append(int(row["person_id"]))
    try:
        sending = list_instances(DECISION_CLASS, status=STATUS_EXECUTING, limit=1000)
    except Exception:
        logger.warning("delegation.inbox: couldn't read the unconfirmed sends", exc_info=True)
        sending = []
    for card in sending:
        person_id = card.approver_person_id
        if person_id is None or person_id in due or card.id in SENDING:
            continue
        last_settle = _LAST_SETTLE.get(person_id)
        if last_settle is None or now - last_settle >= interval:
            due.append(person_id)
    return due


def _mailboxes_due(now: datetime) -> list[int]:
    """People with an added mailbox due a look: Check for replies on, or a
    send from it Gmail never confirmed (``scan_mailboxes`` sorts out which)."""
    from openexecutive.memory.decision_ledger import STATUS_EXECUTING, list_instances

    due: list[int] = []
    try:
        conn = _connect()
        try:
            rows = conn.execute(
                f"SELECT person_id, mailbox FROM {MAILBOXES_TABLE} WHERE checking = 1"  # noqa: S608
            ).fetchall()
        finally:
            conn.close()
    except Exception:
        logger.warning("delegation.inbox: couldn't read which mailboxes to check", exc_info=True)
        rows = []
    for row in rows:
        person_id = int(row["person_id"])
        if person_id not in due and _mailbox_due(person_id, str(row["mailbox"]), now):
            due.append(person_id)
    try:
        sending = list_instances(DECISION_CLASS, status=STATUS_EXECUTING, limit=1000)
    except Exception:
        logger.warning("delegation.inbox: couldn't read the unconfirmed sends", exc_info=True)
        sending = []
    for card in sending:
        approver = card.approver_person_id
        key = str(card_payload(card).get(mailboxes.CARD_KEY) or "")
        if approver is None or approver in due or card.id in SENDING or not gmail_key_mailbox(key):
            continue
        if _mailbox_due(approver, gmail_key_mailbox(key), now):
            due.append(approver)
    return due


async def _scan_due(person_ids: list[int], now: datetime, mailbox_ids: list[int] | None = None) -> None:
    from openexecutive.people.store import get_person

    added = set(mailbox_ids or ())
    for person_id in [*person_ids, *(p for p in mailbox_ids or () if p not in person_ids)]:
        try:
            person = get_person(person_id)
        except Exception:
            logger.warning("delegation.inbox: couldn't read person %s", person_id, exc_info=True)
            continue
        if person is None or person.archived:
            # Not theirs to have any more: waits the interval like a scan.
            if person_id in person_ids:
                _update_watch(person_id, status="act_as_me_off", last_poll_at=now.isoformat())
                _LAST_SETTLE[person_id] = now
            if person_id in added:
                try:
                    _rest(person_id, _flagged(person_id), now + _interval())
                except Exception:
                    logger.warning("delegation.inbox: couldn't rest person %s's mailboxes", person_id, exc_info=True)
            continue
        if person_id in person_ids:
            await scan_person(person, now=now)
        if person_id in added:
            await scan_mailboxes(person, now=now)


def maybe_scan(now: datetime) -> bool:
    """Start the due scans as one task when none is running. True when it
    started one. Never raises."""
    global _scan_task
    try:
        if _scan_task is not None and not _scan_task.done():
            return False
        due = _due(now)
        added = _mailboxes_due(now)
        if not due and not added:
            return False
        from openexecutive.audit.context import unscoped_audit_rows

        with unscoped_audit_rows():
            _scan_task = asyncio.create_task(_scan_due(due, now, added))
        return True
    except Exception:
        logger.exception("delegation.inbox: couldn't start a scan")
        return False
