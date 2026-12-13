"""A department linked to one topic of a Telegram forum group (#1260 part 2).

Its posts go into that topic (``message_thread_id``) instead of General; the
topic is kept on the department, checked by the PATCH route, and offered by
name on the department page from the topics the bot has seen. No network:
the Telegram send is stubbed.
"""
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from openexecutive.api.routes import departments as departments_route
from openexecutive.departments import registry
from openexecutive.departments import store as dept_store
from openexecutive.integrations import chat_directory, telegram_chats
from openexecutive.orchestrator import broadcast_tools

GROUP = -1001234567890
TELEGRAM_TOKEN = "123456789:AAH" + "x" * 32


@pytest.fixture(autouse=True)
def _isolated(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    db = tmp_path / "episodic.db"
    monkeypatch.setattr(dept_store, "DB_PATH", db)
    monkeypatch.setattr(telegram_chats, "DB_PATH", db)
    monkeypatch.setattr("openexecutive.audit.log_event", lambda *a, **k: None)
    for var in ("SLACK_BOT_TOKEN", "DISCORD_BOT_TOKEN", "TELEGRAM_BOT_TOKEN", "DISCORD_GUILD_IDS"):
        monkeypatch.delenv(var, raising=False)
    registry.invalidate()
    chat_directory.clear_cache()
    dept_store.initialize_db()
    dept_store.seed_default_departments()
    yield
    registry.invalidate()
    chat_directory.clear_cache()


@pytest.fixture()
def client() -> TestClient:
    app = FastAPI()
    app.include_router(departments_route.router)
    return TestClient(app)


# --------------------------------------------------------------------------- #
# Stored on the department
# --------------------------------------------------------------------------- #

def test_topic_is_stored_and_read_back() -> None:
    dept_store.update_department("finance", telegram_chat_id=str(GROUP), telegram_topic_id=17)
    dept = dept_store.get_department("finance")
    assert dept is not None
    assert dept.config.telegram_topic_id == 17
    dept_store.update_department("finance", telegram_topic_id=None)
    dept = dept_store.get_department("finance")
    assert dept is not None and dept.config.telegram_topic_id is None


def test_an_older_db_gains_the_column(tmp_path: Path) -> None:
    import sqlite3

    db = tmp_path / "old.db"
    dept_store.initialize_db(db)
    with sqlite3.connect(db) as conn:
        cols = {r[1] for r in conn.execute("PRAGMA table_info(departments)")}
    assert "telegram_topic_id" in cols
    dept_store.initialize_db(db)  # a second boot is a no-op


# --------------------------------------------------------------------------- #
# PATCH /departments/{slug}
# --------------------------------------------------------------------------- #

def test_patch_sets_the_topic_with_its_group(client: TestClient) -> None:
    resp = client.patch(
        "/departments/finance", json={"telegram_chat_id": str(GROUP), "telegram_topic_id": 17}
    )
    assert resp.status_code == 200
    assert resp.json()["config"]["telegram_topic_id"] == 17


def test_patch_refuses_a_topic_without_a_group(client: TestClient) -> None:
    resp = client.patch("/departments/finance", json={"telegram_topic_id": 17})
    assert resp.status_code == 422
    resp = client.patch(
        "/departments/finance", json={"telegram_chat_id": None, "telegram_topic_id": 17}
    )
    assert resp.status_code == 422


@pytest.mark.parametrize("bad", [0, 1, -3, 2**31, "abc"])
def test_patch_refuses_a_topic_id_out_of_range(client: TestClient, bad: Any) -> None:
    resp = client.patch(
        "/departments/finance", json={"telegram_chat_id": str(GROUP), "telegram_topic_id": bad}
    )
    assert resp.status_code == 422


def test_a_new_or_cleared_group_drops_the_topic(client: TestClient) -> None:
    client.patch("/departments/finance", json={"telegram_chat_id": str(GROUP), "telegram_topic_id": 17})

    # Other settings, and the same group again, keep it.
    resp = client.patch("/departments/finance", json={"headcount": 4, "telegram_chat_id": str(GROUP)})
    assert resp.json()["config"]["telegram_topic_id"] == 17

    resp = client.patch("/departments/finance", json={"telegram_chat_id": "-1009999"})
    assert resp.json()["config"]["telegram_topic_id"] is None

    client.patch("/departments/finance", json={"telegram_chat_id": str(GROUP), "telegram_topic_id": 17})
    resp = client.patch("/departments/finance", json={"telegram_chat_id": None})
    assert resp.json()["config"]["telegram_topic_id"] is None


def test_a_topic_on_the_group_already_set(client: TestClient) -> None:
    client.patch("/departments/finance", json={"telegram_chat_id": str(GROUP)})
    resp = client.patch("/departments/finance", json={"telegram_topic_id": 23})
    assert resp.status_code == 200
    assert resp.json()["config"]["telegram_topic_id"] == 23


# --------------------------------------------------------------------------- #
# Posts go to the topic
# --------------------------------------------------------------------------- #

def _stub_send(monkeypatch: pytest.MonkeyPatch) -> list[dict[str, Any]]:
    sent: list[dict[str, Any]] = []

    async def send_message(token: str, chat_id: int, text: str, *, topic_id: int | None = None) -> None:
        sent.append({"chat_id": chat_id, "text": text, "topic_id": topic_id})

    monkeypatch.setattr("openexecutive.integrations.telegram_bot.send_message", send_message)
    monkeypatch.setattr(
        "openexecutive.config.get_settings", lambda: SimpleNamespace(telegram_bot_token=TELEGRAM_TOKEN)
    )
    return sent


async def test_department_message_posts_in_its_topic(monkeypatch: pytest.MonkeyPatch) -> None:
    sent = _stub_send(monkeypatch)
    dept_store.update_department("finance", telegram_chat_id=str(GROUP), telegram_topic_id=17)

    result = json.loads(
        await broadcast_tools.handle_send_department_message(
            {"department_slug": "finance", "integration": "telegram", "text": "Q3 close is Friday"}
        )
    )

    assert result == {"status": "sent", "channel": str(GROUP), "topic": 17}
    assert [(s["chat_id"], s["topic_id"]) for s in sent] == [(GROUP, 17)]


async def test_without_a_topic_it_posts_in_general(monkeypatch: pytest.MonkeyPatch) -> None:
    sent = _stub_send(monkeypatch)
    dept_store.update_department("finance", telegram_chat_id=str(GROUP))

    result = json.loads(
        await broadcast_tools.handle_send_department_message(
            {"department_slug": "finance", "integration": "telegram", "text": "Q3 close is Friday"}
        )
    )

    assert result == {"status": "sent", "channel": str(GROUP)}
    assert [s["topic_id"] for s in sent] == [None]


async def test_department_notice_posts_in_its_topic(monkeypatch: pytest.MonkeyPatch) -> None:
    sent = _stub_send(monkeypatch)
    dept_store.update_department("finance", telegram_chat_id=str(GROUP), telegram_topic_id=17)

    result = await broadcast_tools.post_department_notice("finance", "Welcome aboard")

    assert result["status"] == "sent" and result["integration"] == "telegram"
    assert [(s["chat_id"], s["topic_id"]) for s in sent] == [(GROUP, 17)]


async def test_the_topic_never_reaches_another_app(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[tuple[Any, ...]] = []

    async def post_slack(channel_id: str, text: str) -> dict[str, Any]:
        seen.append((channel_id,))
        return {"status": "sent", "channel": channel_id}

    monkeypatch.setattr(broadcast_tools, "_post_slack_channel", post_slack)
    result = await broadcast_tools._dispatch("slack", "C1", "hi", telegram_topic_id=17)
    assert result["status"] == "sent" and seen == [("C1",)]


# --------------------------------------------------------------------------- #
# Topics the bot has seen, by name
# --------------------------------------------------------------------------- #

def _forum(**extra: Any) -> dict[str, Any]:
    return {"id": GROUP, "type": "supergroup", "title": "Company", "is_forum": True, **extra}


def _topic_update(thread: int, **message: Any) -> dict[str, Any]:
    return {
        "update_id": 1,
        "message": {
            "message_id": 90,
            "chat": _forum(),
            "is_topic_message": True,
            "message_thread_id": thread,
            **message,
        },
    }


def test_a_topic_is_learned_by_name_from_the_message_that_made_it() -> None:
    telegram_chats.record_from_update(
        _topic_update(17, message_id=17, forum_topic_created={"name": "Finance", "icon_color": 1})
    )
    # Any later message in it replies to that creation message.
    telegram_chats.record_from_update(
        _topic_update(
            23, text="hi",
            reply_to_message={"message_id": 23, "forum_topic_created": {"name": "Sales"}},
        )
    )
    topics = telegram_chats.list_topics()[str(GROUP)]
    assert sorted((t.topic_id, t.name) for t in topics) == [(17, "Finance"), (23, "Sales")]


def test_a_renamed_topic_keeps_one_row_and_a_bare_message_keeps_the_name() -> None:
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    telegram_chats.record_from_update(_topic_update(17, forum_topic_edited={"name": "Finance & Ops"}))
    telegram_chats.record_from_update(_topic_update(17, text="no name on this one"))
    topics = telegram_chats.list_topics()[str(GROUP)]
    assert [(t.topic_id, t.name) for t in topics] == [(17, "Finance & Ops")]


def test_reply_threads_and_general_are_not_topics() -> None:
    plain_reply = {
        "update_id": 1,
        "message": {"message_id": 5, "chat": _forum(), "message_thread_id": 4, "text": "re"},
    }
    general = {"update_id": 1, "message": {"message_id": 6, "chat": _forum(), "text": "hi"}}
    private = {
        "update_id": 1,
        "message": {"message_id": 7, "chat": {"id": 42, "type": "private"},
                    "is_topic_message": True, "message_thread_id": 17},
    }
    for update in (plain_reply, general, private):
        telegram_chats.record_from_update(update)
    assert telegram_chats.list_topics() == {}


def test_topics_are_capped_per_group(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(telegram_chats, "MAX_TOPICS", 3)
    for thread in range(10, 16):
        telegram_chats.record_from_update(_topic_update(thread, text="x"))
    assert len(telegram_chats.list_topics()[str(GROUP)]) == 3


def test_forgetting_a_group_forgets_its_topics() -> None:
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    telegram_chats.record_from_update(
        {"my_chat_member": {"chat": _forum(), "new_chat_member": {"status": "left"}}}
    )
    assert telegram_chats.list_topics() == {}


def test_reading_topics_never_creates_the_db(tmp_path: Path) -> None:
    missing = tmp_path / "nothing-here.db"
    assert telegram_chats.list_topics(db_path=missing) == {}
    assert not missing.exists()


async def test_the_directory_offers_the_topics_of_listed_groups(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", TELEGRAM_TOKEN)
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    telegram_chats.record_from_update(_topic_update(23, text="no name seen yet"))

    channels = await chat_directory.list_directory("channels")
    people = await chat_directory.list_directory("people")

    assert [o.id for o in channels.telegram.options] == [str(GROUP)]
    topics = {o.id: o.name for o in channels.telegram_topics[str(GROUP)]}
    assert topics == {"17": "Finance", "23": "Topic 23"}
    assert people.telegram_topics == {}


def test_a_rename_is_not_undone_by_the_next_message() -> None:
    created = {"message_id": 17, "forum_topic_created": {"name": "Finance"}}
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    telegram_chats.record_from_update(_topic_update(17, forum_topic_edited={"name": "Money"}))
    # Later messages still reply to the creation message, old name and all.
    telegram_chats.record_from_update(_topic_update(17, text="hi", reply_to_message=created))
    assert [t.name for t in telegram_chats.list_topics()[str(GROUP)]] == ["Money"]


def test_a_name_first_seen_on_the_creation_message_fills_in() -> None:
    telegram_chats.record_from_update(_topic_update(17, text="before we knew its name"))
    telegram_chats.record_from_update(
        _topic_update(17, text="hi", reply_to_message={"message_id": 17, "forum_topic_created": {"name": "Ops"}})
    )
    assert [t.name for t in telegram_chats.list_topics()[str(GROUP)]] == ["Ops"]


def test_a_group_pushed_out_of_the_list_takes_its_topics(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(telegram_chats, "MAX_ROWS", 1)
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    telegram_chats.record_from_update(
        {"update_id": 2, "message": {"message_id": 1, "chat": {"id": -100555, "type": "supergroup", "title": "B"}}}
    )
    assert telegram_chats.list_topics() == {}


def test_topics_are_read_for_the_groups_asked_only() -> None:
    telegram_chats.record_from_update(_topic_update(17, forum_topic_created={"name": "Finance"}))
    assert telegram_chats.list_topics([]) == {}
    assert telegram_chats.list_topics(["-100555"]) == {}
    assert list(telegram_chats.list_topics([str(GROUP)])) == [str(GROUP)]


def test_the_store_drops_a_topic_against_the_group_as_it_is_when_written() -> None:
    """Two PATCHes racing: one moves the group, one sets a topic it checked
    against the old group. Whichever lands last, no topic is left on a group
    it was not picked for."""
    dept_store.update_department("finance", telegram_chat_id=str(GROUP), telegram_topic_id=17)
    # The group moves while a topic-only write is in flight...
    dept_store.update_department("finance", telegram_chat_id=None)
    dept_store.update_department("finance", telegram_topic_id=23)
    dept = dept_store.get_department("finance")
    assert dept is not None and dept.config.telegram_topic_id is None

    dept_store.update_department("finance", telegram_chat_id=str(GROUP), telegram_topic_id=17)
    dept_store.update_department("finance", telegram_chat_id="-100555")
    dept = dept_store.get_department("finance")
    assert dept is not None and dept.config.telegram_topic_id is None

    dept_store.update_department("finance", telegram_chat_id="-100555", telegram_topic_id=5)
    dept_store.update_department("finance", telegram_chat_id="-100555")
    dept = dept_store.get_department("finance")
    assert dept is not None and dept.config.telegram_topic_id == 5
