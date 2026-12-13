"""A person's own mailboxes, more than one (delegation/mailboxes.py), the
mailbox keys that reach them (delegation/gmail.py), the connect scripts'
--add, and the /delegation/mailboxes routes."""
from __future__ import annotations

import importlib.util
import json
import stat
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from openexecutive.api.routes import delegation as route
from openexecutive.delegation import gmail as gm
from openexecutive.delegation import mailboxes
from openexecutive.delegation import outlook as ol
from openexecutive.memory import episodic
from openexecutive.people import registry as people_registry
from openexecutive.people import store as people_store

EMAIL = "olivia@co.example"
WORK = "olivia@work.example"
HOME = "liv@home.example"
SCRIPTS = Path(__file__).resolve().parents[4] / "scripts"
OWNER = {"x-caller-email": EMAIL}
TEAMMATE = {"x-caller-email": "ben@co.example"}


@pytest.fixture(autouse=True)
def db(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Path]:
    path = tmp_path / "episodic.db"
    monkeypatch.setattr(episodic, "DB_PATH", path)
    monkeypatch.setattr(people_store, "DB_PATH", path)
    episodic.initialize_db(path)
    people_store.initialize_db(path)
    monkeypatch.delenv("OE_LOCAL_LOGIN", raising=False)
    people_registry.invalidate()
    yield path
    people_registry.invalidate()


@pytest.fixture(autouse=True)
def creds(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    directory = tmp_path / "creds"
    directory.mkdir()
    monkeypatch.setattr(gm, "credentials_dir", lambda: directory)
    return directory


def _script(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _google(directory: Path, mailbox: str | None, *, added: bool = False) -> Path:
    script = _script("connect-own-gmail")
    payload = script.credential_payload(EMAIL, f"r-{mailbox}", "cid", "sec", mailbox=mailbox)
    return script.write_credential(directory, EMAIL, payload, added=mailbox if added else None)


def _outlook(directory: Path, mailbox: str, *, added: bool = True) -> Path:
    script = _script("connect-own-outlook")
    payload = script.credential_payload(EMAIL, "r-ms", "cid", "common", personal=False, mailbox=mailbox)
    return script.write_credential(directory, EMAIL, payload, added=mailbox if added else None)


# --------------------------------------------------------------------------- #
# Keys
# --------------------------------------------------------------------------- #


def test_a_first_mailbox_keeps_its_own_address_as_its_key() -> None:
    assert gm.mailbox_key(EMAIL, EMAIL) == EMAIL
    assert gm.mailbox_key(" Olivia@Co.Example ", "") == EMAIL
    key = gm.mailbox_key(EMAIL, " Olivia@Work.Example ")
    assert key == f"{EMAIL}::{WORK}"
    assert gm.key_owner(key) == EMAIL and gm.key_mailbox(key) == WORK
    assert gm.key_owner(EMAIL) == EMAIL and gm.key_mailbox(EMAIL) == ""


def test_an_added_mailbox_is_filed_in_its_owners_folder(creds: Path) -> None:
    key = gm.mailbox_key(EMAIL, WORK)
    assert gm.credential_path(EMAIL) == creds / f"{gm.email_key(EMAIL)}.json"
    assert gm.credential_path(key) == creds / f"{gm.email_key(EMAIL)}.d" / f"{gm.email_key(WORK)}.json"


def test_the_script_writes_an_added_mailbox_the_client_reads(creds: Path) -> None:
    path = _google(creds, WORK, added=True)
    key = gm.mailbox_key(EMAIL, WORK)
    assert path == gm.credential_path(key)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert stat.S_IMODE(path.parent.stat().st_mode) == 0o700
    cred = gm.load_credential(key)
    assert cred is not None and cred.refresh_token == f"r-{WORK}"
    assert gm.mailbox_of(key) == WORK
    assert gm.credential_provider(key) == "google"
    # It isn't the person's first mailbox, which they haven't connected.
    assert gm.load_credential(EMAIL) is None


def test_an_added_file_naming_another_mailbox_or_person_is_ignored(creds: Path) -> None:
    path = _google(creds, WORK, added=True)
    data = json.loads(path.read_text())
    data["mailbox"] = HOME
    path.write_text(json.dumps(data))
    assert gm.load_credential(gm.mailbox_key(EMAIL, WORK)) is None
    data.update(mailbox=WORK, email="mallory@co.example")
    path.write_text(json.dumps(data))
    assert gm.load_credential(gm.mailbox_key(EMAIL, WORK)) is None


def test_an_added_outlook_mailbox_opens_with_the_outlook_client(creds: Path) -> None:
    _outlook(creds, WORK)
    key = gm.mailbox_key(EMAIL, WORK)
    assert gm.credential_provider(key) == "microsoft"
    client = gm.gmail_for(key)
    assert isinstance(client, ol.DelegateOutlook)
    assert client.mailbox == WORK
    cred = ol.load_credential(key)
    assert cred is not None and cred.refresh_token == "r-ms"


def test_a_rotated_outlook_sign_in_is_saved_in_the_added_file(creds: Path) -> None:
    path = _outlook(creds, WORK)
    ol._store_rotated(gm.mailbox_key(EMAIL, WORK), "r-ms", "r-new", None)
    assert json.loads(path.read_text())["microsoft"]["refresh_token"] == "r-new"


async def test_each_mailbox_is_checked_against_its_own_address(creds: Path) -> None:
    class Opens:
        def __init__(self, address: str) -> None:
            self.address = address

        async def profile_email(self) -> str:
            return self.address

    _google(creds, WORK, added=True)
    key = gm.mailbox_key(EMAIL, WORK)
    assert await gm.gmail_status(key, gmail=Opens(WORK)) == "connected"
    assert await gm.gmail_status(key, gmail=Opens(HOME)) == "mismatch"


async def test_the_executives_own_address_is_never_an_added_mailbox(creds: Path) -> None:
    from openexecutive.config import get_settings

    exec_address = get_settings().exec_email_address
    assert await gm.gmail_status(gm.mailbox_key(EMAIL, exec_address)) == "shared_mailbox"


# --------------------------------------------------------------------------- #
# The list
# --------------------------------------------------------------------------- #


def test_no_sign_in_no_mailboxes() -> None:
    assert mailboxes.list_for(1, EMAIL) == []
    assert mailboxes.list_for(1, None) == []
    assert mailboxes.default_for(1, EMAIL) is None


def test_the_first_mailbox_is_listed_first_and_starts_new_emails(creds: Path) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    _outlook(creds, HOME)
    boxes = mailboxes.list_for(1, EMAIL)
    assert [(b.address, b.provider, b.first, b.default) for b in boxes] == [
        (EMAIL, "google", True, True),
        (HOME, "microsoft", False, False),
        (WORK, "google", False, False),
    ]
    assert [b.key for b in boxes] == [EMAIL, gm.mailbox_key(EMAIL, HOME), gm.mailbox_key(EMAIL, WORK)]
    assert all(b.id == gm.email_key(b.address) for b in boxes)
    assert mailboxes.own_addresses(EMAIL) == {EMAIL, HOME, WORK}


def test_a_first_mailbox_with_another_address_is_listed_by_that_address(creds: Path) -> None:
    _google(creds, WORK)
    boxes = mailboxes.list_for(1, EMAIL)
    assert [(b.key, b.address, b.first) for b in boxes] == [(EMAIL, WORK, True)]


def test_an_added_mailbox_alone_is_the_default(creds: Path) -> None:
    _google(creds, WORK, added=True)
    assert mailboxes.default_for(1, EMAIL) == mailboxes.list_for(1, EMAIL)[0]


def test_a_file_not_where_its_key_says_is_not_listed(creds: Path) -> None:
    path = _google(creds, WORK, added=True)
    path.rename(path.parent / "copied.json")
    (path.parent / "junk.json").write_text("not json")
    assert mailboxes.list_for(1, EMAIL) == []


def test_names_and_the_default_are_kept_per_person(creds: Path) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    assert mailboxes.rename(1, WORK, "  Work\n stuff ") == "Work stuff"
    mailboxes.make_default(1, WORK)
    boxes = {b.address: b for b in mailboxes.list_for(1, EMAIL)}
    assert boxes[WORK].name == "Work stuff" and boxes[WORK].label == "Work stuff"
    assert boxes[WORK].default and not boxes[EMAIL].default
    assert boxes[EMAIL].label == EMAIL
    # Another person with the same files sees none of it.
    assert all(not b.name and b.default == b.first for b in mailboxes.list_for(2, EMAIL))
    mailboxes.make_default(1, EMAIL)
    assert mailboxes.default_for(1, EMAIL).address == EMAIL  # type: ignore[union-attr]


def test_a_name_too_long_is_refused() -> None:
    with pytest.raises(ValueError):
        mailboxes.rename(1, WORK, "x" * (mailboxes.NAME_MAX + 1))


def test_removing_a_mailbox_deletes_its_sign_in(creds: Path) -> None:
    _google(creds, None)
    path = _google(creds, WORK, added=True)
    mailboxes.make_default(1, WORK)
    box = mailboxes.find(1, EMAIL, gm.email_key(WORK))
    assert box is not None
    mailboxes.remove(1, box)
    assert not path.exists()
    assert [(b.address, b.default) for b in mailboxes.list_for(1, EMAIL)] == [(EMAIL, True)]


def test_removing_the_first_mailbox_takes_a_copy_added_beside_it(creds: Path) -> None:
    first = _google(creds, WORK)
    copy = _google(creds, WORK, added=True)
    assert [b.address for b in mailboxes.list_for(1, EMAIL)] == [WORK]
    mailboxes.remove(1, mailboxes.list_for(1, EMAIL)[0])
    assert not first.exists() and not copy.exists()
    assert mailboxes.list_for(1, EMAIL) == []


@pytest.mark.parametrize("script_name", ["connect-own-gmail", "connect-own-outlook"])
def test_add_never_lands_on_the_first_mailbox(creds: Path, script_name: str) -> None:
    script = _script(script_name)
    # Nothing connected yet: only their own address is the first one's place.
    assert "without --add" in script.add_conflict(creds, EMAIL, EMAIL.upper())
    assert script.add_conflict(creds, EMAIL, WORK) == ""
    # Their first mailbox opens WORK: adding WORK again, or their own
    # address (whose file is the first one's), is refused.
    _google(creds, WORK)
    assert script.first_mailbox(creds, EMAIL) == WORK
    assert "already your first mailbox" in script.add_conflict(creds, EMAIL, WORK)
    assert "without --add" in script.add_conflict(creds, EMAIL, EMAIL)
    assert script.add_conflict(creds, EMAIL, HOME) == ""


def test_a_mailbox_is_picked_by_name_address_or_id_else_the_default(creds: Path) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    mailboxes.rename(1, WORK, "Work")
    work = gm.mailbox_key(EMAIL, WORK)
    assert mailboxes.resolve(1, EMAIL, " work ").key == work  # type: ignore[union-attr]
    assert mailboxes.resolve(1, EMAIL, WORK).key == work  # type: ignore[union-attr]
    assert mailboxes.resolve(1, EMAIL, gm.email_key(WORK)).key == work  # type: ignore[union-attr]
    assert mailboxes.resolve(1, EMAIL, "").key == EMAIL  # type: ignore[union-attr]
    assert mailboxes.resolve(1, EMAIL, "Home") is None
    # Another person's names never match.
    assert mailboxes.resolve(2, EMAIL, "work") is None
    assert mailboxes.several(EMAIL) and not mailboxes.several("ben@co.example")
    assert mailboxes.label_for(1, EMAIL, work) == "Work"
    assert mailboxes.label_for(1, EMAIL, EMAIL) == EMAIL


def test_a_draft_row_keeps_the_mailbox_id_and_finds_its_key_again(creds: Path) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    work = gm.mailbox_key(EMAIL, WORK)
    assert mailboxes.id_of(EMAIL) == ""
    assert mailboxes.id_of(work) == gm.email_key(WORK)
    assert mailboxes.key_by_id(1, EMAIL, mailboxes.id_of(work)) == work
    assert mailboxes.key_by_id(1, EMAIL, None) == EMAIL
    # A mailbox removed since, or an id that is not one, opens none: never
    # their first instead.
    assert mailboxes.key_by_id(1, EMAIL, gm.email_key(HOME)) == ""
    assert mailboxes.key_by_id(1, EMAIL, "../x") == ""


def test_find_takes_only_an_id() -> None:
    assert mailboxes.find(1, EMAIL, "../etc") is None


# --------------------------------------------------------------------------- #
# Routes
# --------------------------------------------------------------------------- #


@pytest.fixture
def audit(monkeypatch: pytest.MonkeyPatch) -> list[tuple[str, dict[str, Any]]]:
    events: list[tuple[str, dict[str, Any]]] = []
    monkeypatch.setattr("openexecutive.audit.log_event", lambda et, summary, **kw: events.append((et, kw)))
    return events


@pytest.fixture
def client(audit: list[Any]) -> TestClient:
    people_store.upsert_person(full_name="Olivia Owner", is_principal=True, email=EMAIL)
    people_store.upsert_person(full_name="Ben Teammate", email="ben@co.example")
    people_registry.invalidate()
    app = FastAPI()
    app.include_router(route.router)
    return TestClient(app)


def test_the_list_is_the_callers_own(client: TestClient, creds: Path) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    body = client.get("/delegation/mailboxes", headers=OWNER).json()
    assert [m["address"] for m in body["mailboxes"]] == [EMAIL, WORK]
    assert body["add_command"].endswith("--email olivia@co.example --add")
    assert body["outlook_add_command"].endswith("--email olivia@co.example --add")
    assert client.get("/delegation/mailboxes", headers=TEAMMATE).json()["mailboxes"] == []


def test_a_mailbox_is_renamed_and_made_the_default(
    client: TestClient, creds: Path, audit: list[tuple[str, dict[str, Any]]]
) -> None:
    _google(creds, None)
    _google(creds, WORK, added=True)
    work = gm.email_key(WORK)
    body = client.patch(f"/delegation/mailboxes/{work}", json={"name": "Work", "default": True}, headers=OWNER).json()
    assert [(m["name"], m["default"]) for m in body["mailboxes"]] == [("", False), ("Work", True)]
    event, kw = audit[-1]
    assert event == "delegation_mailbox_changed" and kw["private"] is True
    assert WORK not in json.dumps(kw["details"])


def test_a_bad_change_is_refused(client: TestClient, creds: Path) -> None:
    _google(creds, WORK, added=True)
    work = gm.email_key(WORK)
    assert client.patch(f"/delegation/mailboxes/{work}", json={"name": "x" * 41}, headers=OWNER).status_code == 422
    assert client.patch(f"/delegation/mailboxes/{work}", json={"default": False}, headers=OWNER).status_code == 422
    assert client.patch(f"/delegation/mailboxes/{work}", json={"other": 1}, headers=OWNER).status_code == 422
    # Someone else's mailbox isn't on their list.
    resp = client.patch(f"/delegation/mailboxes/{work}", json={"name": "Mine"}, headers=TEAMMATE)
    assert resp.status_code == 404 and resp.json()["detail"]["code"] == "mailbox_not_found"


def test_a_mailbox_is_removed(client: TestClient, creds: Path, audit: list[tuple[str, dict[str, Any]]]) -> None:
    _google(creds, None)
    path = _google(creds, WORK, added=True)
    work = gm.email_key(WORK)
    assert client.delete(f"/delegation/mailboxes/{work}", headers=TEAMMATE).status_code == 404
    assert path.exists()
    body = client.delete(f"/delegation/mailboxes/{work}", headers=OWNER).json()
    assert [m["address"] for m in body["mailboxes"]] == [EMAIL]
    assert not path.exists()
    assert audit[-1][0] == "delegation_mailbox_removed"


def test_check_for_replies_turns_on_per_mailbox(
    client: TestClient, creds: Path, audit: list[tuple[str, dict[str, Any]]], monkeypatch: pytest.MonkeyPatch,
) -> None:
    from openexecutive.delegation import inbox
    from openexecutive.delegation.settings import set_enabled

    _google(creds, None)
    _google(creds, WORK, added=True)
    work = gm.email_key(WORK)
    owner = people_store.find_person_by_email(EMAIL)
    assert owner is not None and owner.id is not None
    checked: list[str] = []

    async def status(address: str | None, **_: Any) -> str:
        checked.append(str(address))
        return "connected"

    monkeypatch.setattr(route, "gmail_status", status)
    # As you off: it couldn't work yet.
    resp = client.patch(f"/delegation/mailboxes/{work}", json={"checking": True}, headers=OWNER)
    assert resp.status_code == 409 and resp.json()["detail"]["code"] == "act_as_me_off"
    set_enabled(owner.id, True, updated_by="test")
    body = client.patch(f"/delegation/mailboxes/{work}", json={"checking": True}, headers=OWNER).json()
    assert checked == [gm.mailbox_key(EMAIL, WORK)]
    assert [(m["checking"], m["status"]) for m in body["mailboxes"]] == [(False, None), (True, "waiting")]
    assert audit[-1][0] == "delegation_mailbox_checking_changed" and WORK not in json.dumps(audit[-1][1])
    # The first mailbox's is Draft replies to my inbox.
    assert not inbox.get_watch(owner.id).enabled
    client.patch(f"/delegation/mailboxes/{gm.email_key(EMAIL)}", json={"checking": True}, headers=OWNER)
    assert inbox.get_watch(owner.id).enabled
    body = client.patch(f"/delegation/mailboxes/{work}", json={"checking": False}, headers=OWNER).json()
    assert body["mailboxes"][1]["checking"] is False


def test_a_card_from_an_added_mailbox_sends_only_while_it_is_checked(
    client: TestClient, creds: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    import asyncio

    from openexecutive.delegation import reply_send
    from openexecutive.delegation.settings import set_enabled

    _google(creds, WORK, added=True)
    owner = people_store.find_person_by_email(EMAIL)
    assert owner is not None and owner.id is not None
    set_enabled(owner.id, True, updated_by="test")
    key = gm.mailbox_key(EMAIL, WORK)

    class Box:
        email = key

        async def profile_email(self) -> str:
            return WORK

    monkeypatch.setattr("openexecutive.delegation.inbox._client_slot_active", lambda: False)
    with pytest.raises(reply_send.SendRefused) as refused:
        asyncio.run(reply_send.mailbox_ready(owner, key, Box()))
    assert refused.value.code == "inbox_off"
    mailboxes.set_checking(owner.id, WORK, True)
    assert isinstance(asyncio.run(reply_send.mailbox_ready(owner, key, Box())), Box)
