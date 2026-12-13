"""Telegram chats the bot has seen, so the People and department pickers can
offer them by name.

Telegram's Bot API has no way to list the people or groups a bot can reach,
so the webhook records each chat an update comes from (``record_from_update``):
one row per chat in the ``telegram_chats`` table of the episodic DB, keyed on
the chat id, with its type, its title (a group) or name (a private chat), its
@username and when it was first and last seen. Private chats become people
picker options and groups become channel picker options
(``integrations.chat_directory``).

Only a webhook whose secret checked out records anything: without
``TELEGRAM_WEBHOOK_SECRET`` anyone could post a made-up update and put a
name of their choosing next to a chat id. A row is a suggestion only; it
grants nothing (the roster still decides who is answered).

Topics of a forum group are kept the same way, in ``telegram_topics``: one row
per (group, topic) with the topic's name, learned from the message that
created or renamed it (a message in a topic carries that one as the message it
replies to). The department page offers them by name; Telegram has no API that
lists a group's topics either.

Reads never create the table, so an unconfigured DB reads as empty. The table
keeps the ``MAX_ROWS`` most recently seen chats, and ``MAX_TOPICS`` topics a
group.
"""
from __future__ import annotations

import logging
import os
import sqlite3
from collections.abc import Generator, Iterable
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict

logger = logging.getLogger(__name__)

TABLE = "telegram_chats"
DB_PATH = Path(os.environ.get("EPISODIC_DB_PATH", "./episodic_memory.db"))

# Chat types the pickers use: a private chat is a person, a group or
# supergroup is a room. Telegram channels (broadcast) send ``channel_post``
# updates the bot does not handle, so they are never recorded.
PERSON_TYPES = frozenset({"private"})
GROUP_TYPES = frozenset({"group", "supergroup"})
# Kept per kind (people, groups), newest first, so a flood of new groups
# can never push the people out, or the other way round.
MAX_ROWS = 250
_MAX_TEXT = 200
MAX_TOPICS = 100
TOPICS_TABLE = "telegram_topics"

_DDL = f"""
    CREATE TABLE IF NOT EXISTS {TABLE} (
        chat_id TEXT PRIMARY KEY,
        chat_type TEXT NOT NULL,
        title TEXT NOT NULL DEFAULT '',
        username TEXT NOT NULL DEFAULT '',
        first_seen_at TEXT NOT NULL,
        last_seen_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_telegram_chats_seen
        ON {TABLE}(chat_type, last_seen_at DESC);
    CREATE TABLE IF NOT EXISTS {TOPICS_TABLE} (
        chat_id TEXT NOT NULL,
        topic_id INTEGER NOT NULL,
        name TEXT NOT NULL DEFAULT '',
        first_seen_at TEXT NOT NULL,
        last_seen_at TEXT NOT NULL,
        PRIMARY KEY (chat_id, topic_id)
    );
"""


class TelegramChat(BaseModel):
    model_config = ConfigDict(frozen=True)

    chat_id: str
    chat_type: str
    title: str
    username: str
    first_seen_at: str
    last_seen_at: str


class TelegramTopic(BaseModel):
    model_config = ConfigDict(frozen=True)

    chat_id: str
    topic_id: int
    name: str
    first_seen_at: str
    last_seen_at: str


def _resolve(db_path: Path | None) -> Path:
    return db_path if db_path is not None else DB_PATH


@contextmanager
def _conn(db_path: Path | None) -> Generator[sqlite3.Connection, None, None]:
    conn = sqlite3.connect(str(_resolve(db_path)))
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def initialize_db(db_path: Path | None = None) -> None:
    with _conn(db_path) as conn:
        conn.executescript(_DDL)


def _clip(value: Any) -> str:
    return str(value).strip()[:_MAX_TEXT] if isinstance(value, str) else ""


def record_chat(
    chat: dict[str, Any], *, now: datetime | None = None, db_path: Path | None = None
) -> bool:
    """Upsert one Telegram ``Chat`` object. Returns whether a row was written
    (False for a type the pickers don't use or a chat without an id)."""
    chat_id = chat.get("id")
    chat_type = chat.get("type")
    if not isinstance(chat_id, int) or isinstance(chat_id, bool):
        return False
    if chat_type not in PERSON_TYPES and chat_type not in GROUP_TYPES:
        return False
    if chat_type in PERSON_TYPES:
        title = " ".join(
            part for part in (_clip(chat.get("first_name")), _clip(chat.get("last_name"))) if part
        )
    else:
        title = _clip(chat.get("title"))
    username = _clip(chat.get("username")).lstrip("@")
    stamp = (now or datetime.now(UTC)).isoformat()
    with _conn(db_path) as conn:
        conn.executescript(_DDL)
        conn.execute(
            f"""
            INSERT INTO {TABLE} (chat_id, chat_type, title, username, first_seen_at, last_seen_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
                chat_type = excluded.chat_type,
                title = CASE WHEN excluded.title != '' THEN excluded.title ELSE {TABLE}.title END,
                username = excluded.username,
                last_seen_at = excluded.last_seen_at
            """,
            (str(chat_id), chat_type, title, username, stamp, stamp),
        )
        kind = PERSON_TYPES if chat_type in PERSON_TYPES else GROUP_TYPES
        marks = ",".join("?" for _ in kind)
        conn.execute(
            f"""
            DELETE FROM {TABLE} WHERE chat_type IN ({marks}) AND chat_id NOT IN (
                SELECT chat_id FROM {TABLE} WHERE chat_type IN ({marks})
                ORDER BY last_seen_at DESC LIMIT ?
            )
            """,
            (*sorted(kind), *sorted(kind), MAX_ROWS),
        )
        # A group pushed out above takes its topics with it, so the topics
        # stay bounded by the groups kept.
        conn.execute(f"DELETE FROM {TOPICS_TABLE} WHERE chat_id NOT IN (SELECT chat_id FROM {TABLE})")
    return True


def _topic_name(message: dict[str, Any]) -> tuple[str, bool]:
    """The topic's name when this message shows it, and whether it is the
    current one. The service message that created or renamed the topic is;
    the creation message any other message in it replies to may be a name
    the topic has since dropped, so it only fills in a name not yet known."""
    for key in ("forum_topic_edited", "forum_topic_created"):
        event = message.get(key)
        if isinstance(event, dict) and (name := _clip(event.get("name"))):
            return name, True
    replied = message.get("reply_to_message")
    if isinstance(replied, dict):
        event = replied.get("forum_topic_created")
        if isinstance(event, dict) and (name := _clip(event.get("name"))):
            return name, False
    return "", False


def record_topic(
    message: dict[str, Any], *, now: datetime | None = None, db_path: Path | None = None
) -> bool:
    """Upsert the forum topic a group message was sent in. Returns whether a
    row was written (False outside a topic)."""
    from openexecutive.integrations.telegram_bot import _topic_id

    chat = message.get("chat")
    if not isinstance(chat, dict) or chat.get("type") not in GROUP_TYPES:
        return False
    chat_id = chat.get("id")
    topic_id = _topic_id(message)
    if not isinstance(chat_id, int) or isinstance(chat_id, bool) or topic_id is None:
        return False
    name, current = _topic_name(message)
    stamp = (now or datetime.now(UTC)).isoformat()
    with _conn(db_path) as conn:
        conn.executescript(_DDL)
        conn.execute(
            f"""
            INSERT INTO {TOPICS_TABLE} (chat_id, topic_id, name, first_seen_at, last_seen_at)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(chat_id, topic_id) DO UPDATE SET
                name = CASE
                    WHEN excluded.name != '' AND (? OR {TOPICS_TABLE}.name = '') THEN excluded.name
                    ELSE {TOPICS_TABLE}.name
                END,
                last_seen_at = excluded.last_seen_at
            """,
            (str(chat_id), topic_id, name, stamp, stamp, int(current)),
        )
        conn.execute(
            f"""
            DELETE FROM {TOPICS_TABLE} WHERE chat_id = ? AND topic_id NOT IN (
                SELECT topic_id FROM {TOPICS_TABLE} WHERE chat_id = ?
                ORDER BY last_seen_at DESC LIMIT ?
            )
            """,
            (str(chat_id), str(chat_id), MAX_TOPICS),
        )
    return True


def forget_chat(chat_id: int | str, *, db_path: Path | None = None) -> None:
    """Drop a chat (a group Telegram moved to a new supergroup id) and its
    topics."""
    for table in (TABLE, TOPICS_TABLE):
        try:
            with _conn(db_path) as conn:
                conn.execute(f"DELETE FROM {table} WHERE chat_id = ?", (str(chat_id),))
        except sqlite3.OperationalError:
            pass  # no table yet: nothing to forget


def record_from_update(update: dict[str, Any], *, db_path: Path | None = None) -> None:
    """Record the chat a webhook update came from. Best-effort: a failure is
    logged and never stops the update being handled."""
    try:
        message = update.get("message")
        if isinstance(message, dict):
            chat = message.get("chat")
            if isinstance(chat, dict):
                # A group upgraded to a supergroup: the old id stops working.
                migrated_to = message.get("migrate_to_chat_id")
                if isinstance(migrated_to, int) and isinstance(chat.get("id"), int):
                    forget_chat(chat["id"], db_path=db_path)
                    return
                if record_chat(chat, db_path=db_path):
                    record_topic(message, db_path=db_path)
            return
        # The bot was added to (or removed from) a group.
        member = update.get("my_chat_member")
        if isinstance(member, dict) and isinstance(member.get("chat"), dict):
            status = (member.get("new_chat_member") or {}).get("status")
            if status in {"left", "kicked"}:
                forget_chat(member["chat"].get("id", ""), db_path=db_path)
            else:
                record_chat(member["chat"], db_path=db_path)
    except Exception:
        logger.exception("Telegram: could not record the chat an update came from")


def list_chats(kind: str, *, db_path: Path | None = None) -> list[TelegramChat]:
    """Chats seen, most recent first. ``kind`` is ``"people"`` (private
    chats) or ``"groups"``."""
    types = PERSON_TYPES if kind == "people" else GROUP_TYPES
    marks = ",".join("?" for _ in types)
    if not _resolve(db_path).exists():
        return []
    try:
        with _conn(db_path) as conn:
            rows = conn.execute(
                f"SELECT * FROM {TABLE} WHERE chat_type IN ({marks}) "
                "ORDER BY last_seen_at DESC LIMIT ?",
                (*sorted(types), MAX_ROWS),
            ).fetchall()
    except sqlite3.OperationalError:
        return []  # no DB or table yet
    return [TelegramChat(**dict(r)) for r in rows]


def list_topics(
    chat_ids: Iterable[str] | None = None, *, db_path: Path | None = None
) -> dict[str, list[TelegramTopic]]:
    """The topics seen in these groups (every group when None), by group chat
    id, most recent first."""
    wanted = None if chat_ids is None else sorted({str(c) for c in chat_ids})
    if wanted == [] or not _resolve(db_path).exists():
        return {}
    where = "" if wanted is None else f"WHERE chat_id IN ({','.join('?' for _ in wanted)})"
    try:
        with _conn(db_path) as conn:
            rows = conn.execute(
                f"SELECT * FROM {TOPICS_TABLE} {where} ORDER BY chat_id, last_seen_at DESC",
                tuple(wanted or ()),
            ).fetchall()
    except sqlite3.OperationalError:
        return {}  # no DB or table yet
    out: dict[str, list[TelegramTopic]] = {}
    for r in rows:
        topic = TelegramTopic(**dict(r))
        out.setdefault(topic.chat_id, []).append(topic)
    return out
