"""A person's own mailboxes: more than one, each with a name they choose.

A person used to lend the Executive one mailbox of their own (Act as me).
They may now add more (work, personal, a board they sit on). Each one is its
own sign-in, in its own credential file:

- their **first** mailbox is filed under their own address, exactly as before
  (``gmail.credential_path(person_email)``), so nothing already connected
  moves;
- every **added** one is filed in ``<their file's stem>.d/`` and reached by a
  mailbox key, ``person::mailbox`` (``gmail.mailbox_key``). Every client and
  check that takes an address for a mailbox takes a key too: ``gmail_for``,
  ``gmail_status``, ``mailbox_of``, both credential loaders.

The files say which mailboxes exist, so whatever writes a credential (the
connect scripts, or a hosted control plane) adds a mailbox just by writing
its file. This module only lists them and keeps what the person chose for
each: a name, and which one a brand-new email starts from. That choice is
stored per person (``delegation_mailboxes``), keyed by the mailbox's address.

**Privacy.** A mailbox belongs to the person who added it, like their first
one: listed only for them, and its name is theirs.

Nothing here holds or refuses a step: sending from any mailbox is the same
step, decided the same way, as sending from the first.
"""
from __future__ import annotations

import json
import logging
import re
import sqlite3
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from openexecutive.delegation import gmail as mail
from openexecutive.delegation.schema import MAILBOXES_TABLE, ensure_schema

logger = logging.getLogger(__name__)

# A name the person gives a mailbox ("Work", "Lakeside board").
NAME_MAX = 40
_CONTROL = re.compile(r"[\x00-\x1f\x7f]")
# What a mailbox's address must look like before it is listed.
_ADDRESS = re.compile(r"^[^@\s:]+@[^@\s:]+\.[^@\s:]+$")
# A mailbox's id in a URL: the hash its file is named by, so the address
# itself is never in a path.
_ID = re.compile(r"^[0-9a-f]{16}$")


@dataclass(frozen=True)
class Mailbox:
    key: str           # what reaches it: their address, or person::mailbox
    id: str            # stable, address-free id (gmail.email_key of the address)
    address: str       # the address it sends from
    provider: str      # "google" or "microsoft"
    name: str          # the person's name for it, or ""
    default: bool      # a brand-new email starts from here
    first: bool        # filed under their own address (connected before the list existed)

    @property
    def label(self) -> str:
        """What to call it to the person: their name for it, else its address."""
        return self.name or self.address


def _connect(db_path: Path | None = None) -> sqlite3.Connection:
    from openexecutive.memory import episodic

    conn = sqlite3.connect(str(db_path or episodic.DB_PATH))
    conn.row_factory = sqlite3.Row
    ensure_schema(conn)
    return conn


def clean_name(name: str) -> str:
    """``name`` as kept: trimmed, one line, at most ``NAME_MAX`` characters.
    Raises ValueError for anything else."""
    text = " ".join(_CONTROL.sub(" ", name or "").split())
    if len(text) > NAME_MAX:
        raise ValueError(f"A name is at most {NAME_MAX} characters.")
    return text


def _read(path: Path) -> dict[str, object] | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        logger.warning("delegation.mailboxes: unreadable credential file %s", path.name)
        return None
    return data if isinstance(data, dict) else None


def _provider(data: dict[str, object]) -> str:
    return "microsoft" if data.get("provider") == "microsoft" else mail.PROVIDER


def _found(person_email: str, *, directory: Path | None = None) -> list[tuple[str, str, str, bool]]:
    """Every mailbox ``person_email`` has a credential for, as (key, address,
    provider, first): their first one, then each added one whose file is
    filed where its key says and names that mailbox."""
    owner = mail.normalize_email(person_email)
    if not owner or mail.MAILBOX_SEP in owner:
        return []
    out: list[tuple[str, str, str, bool]] = []
    seen: set[str] = set()
    first = mail.credential_path(owner, directory=directory)
    if first.is_file():
        data = _read(first)
        if data is not None and mail.file_matches(owner, data):
            address = mail.mailbox_of(owner, directory=directory)
            out.append((owner, address, _provider(data), True))
            seen.add(address)
    folder = mail.added_dir(owner, directory=directory)
    if not folder.is_dir():
        return out
    added: list[tuple[str, str, str, bool]] = []
    for path in folder.glob("*.json"):
        data = _read(path)
        if data is None:
            continue
        address = mail.normalize_email(str(data.get("mailbox") or ""))
        if not _ADDRESS.match(address) or address in seen:
            continue
        key = mail.mailbox_key(owner, address)
        # Only a file that its own key would open: one copied or renamed
        # into the folder by hand is left alone.
        if mail.credential_path(key, directory=directory) != path or not mail.file_matches(key, data):
            continue
        seen.add(address)
        added.append((key, address, _provider(data), False))
    return out + sorted(added, key=lambda row: row[1])


def _prefs(person_id: int, db_path: Path | None = None) -> dict[str, sqlite3.Row]:
    with _connect(db_path) as conn:
        rows = conn.execute(
            f"SELECT mailbox, name, is_default FROM {MAILBOXES_TABLE} WHERE person_id = ?",
            (person_id,),
        ).fetchall()
    return {str(row["mailbox"]): row for row in rows}


def list_for(
    person_id: int,
    person_email: str | None,
    *,
    directory: Path | None = None,
    db_path: Path | None = None,
) -> list[Mailbox]:
    """``person_email``'s own mailboxes, their first one first. Exactly one is
    ``default``: the one they chose, else the first listed."""
    found = _found(person_email or "", directory=directory)
    if not found:
        return []
    prefs = _prefs(person_id, db_path)
    chosen = next((address for _, address, _, _ in found if prefs.get(address) and prefs[address]["is_default"]), None)
    default = chosen or found[0][1]
    return [
        Mailbox(
            key=key,
            id=mail.email_key(address),
            address=address,
            provider=provider,
            name=str(prefs[address]["name"] or "") if address in prefs else "",
            default=address == default,
            first=first,
        )
        for key, address, provider, first in found
    ]


def find(
    person_id: int,
    person_email: str | None,
    mailbox_id: str,
    *,
    directory: Path | None = None,
    db_path: Path | None = None,
) -> Mailbox | None:
    """The person's mailbox with ``mailbox_id``, or None."""
    if not _ID.match(mailbox_id or ""):
        return None
    return next(
        (box for box in list_for(person_id, person_email, directory=directory, db_path=db_path) if box.id == mailbox_id),
        None,
    )


def default_for(
    person_id: int,
    person_email: str | None,
    *,
    directory: Path | None = None,
    db_path: Path | None = None,
) -> Mailbox | None:
    """The mailbox a brand-new email starts from, or None with none."""
    return next(
        (box for box in list_for(person_id, person_email, directory=directory, db_path=db_path) if box.default),
        None,
    )


def own_addresses(person_email: str | None, *, directory: Path | None = None) -> set[str]:
    """Every address that is the person's own: their sign-in address and each
    mailbox they connected. Mail from any of them is theirs."""
    owner = mail.normalize_email(person_email)
    if not owner:
        return set()
    return {owner} | {address for _, address, _, _ in _found(owner, directory=directory)}


def _now() -> str:
    return datetime.now(UTC).isoformat()


def rename(person_id: int, address: str, name: str, *, db_path: Path | None = None) -> str:
    """Keep ``name`` for the person's mailbox ``address`` ("" clears it).
    Returns the name as kept. Raises ValueError for a name that can't be."""
    kept = clean_name(name)
    with _connect(db_path) as conn:
        conn.execute(
            f"INSERT INTO {MAILBOXES_TABLE} (person_id, mailbox, name, is_default, updated_at) "
            "VALUES (?, ?, ?, 0, ?) "
            "ON CONFLICT(person_id, mailbox) DO UPDATE SET name = excluded.name, updated_at = excluded.updated_at",
            (person_id, mail.normalize_email(address), kept, _now()),
        )
    return kept


def make_default(person_id: int, address: str, *, db_path: Path | None = None) -> None:
    """Start the person's brand-new emails from ``address``."""
    target = mail.normalize_email(address)
    now = _now()
    with _connect(db_path) as conn:
        conn.execute(
            f"UPDATE {MAILBOXES_TABLE} SET is_default = 0, updated_at = ? WHERE person_id = ? AND mailbox != ?",
            (now, person_id, target),
        )
        conn.execute(
            f"INSERT INTO {MAILBOXES_TABLE} (person_id, mailbox, name, is_default, updated_at) "
            "VALUES (?, ?, '', 1, ?) "
            "ON CONFLICT(person_id, mailbox) DO UPDATE SET is_default = 1, updated_at = excluded.updated_at",
            (person_id, target, now),
        )


def remove(person_id: int, box: Mailbox, *, directory: Path | None = None, db_path: Path | None = None) -> None:
    """Take ``box`` off the person's list: its sign-in file and its name go.
    Its mail stays where it is; the Executive just stops reaching it."""
    mail.credential_path(box.key, directory=directory).unlink(missing_ok=True)
    if box.first:
        # A copy of the same mailbox added beside the first (never listed:
        # the first one shows) goes too, or it would show up once this is gone.
        shadow = mail.mailbox_key(box.key, box.address)
        if shadow != box.key:
            mail.credential_path(shadow, directory=directory).unlink(missing_ok=True)
    with _connect(db_path) as conn:
        conn.execute(
            f"DELETE FROM {MAILBOXES_TABLE} WHERE person_id = ? AND mailbox = ?",
            (person_id, box.address),
        )
