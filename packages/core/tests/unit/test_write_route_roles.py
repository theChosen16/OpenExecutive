"""Every write route is either everyone's or administration, and an
administration route answers a teammate with a refusal before it changes
anything.

Administration (the roles, CLAUDE.md): the People list and roles, the company
profile and company-wide memory, company-wide settings (the agents and their
voices, the workspace, resuming the Executive, the safety level, how a
decision class runs) and the company simulator / client slots. Everything
else is everyone's: a route there may still act only on the caller's own
things, but that is privacy, not a role.

A new write route fails ``test_every_write_route_is_classified`` until it is
listed below, so whoever adds one says which it is. Listing it under
``ADMIN`` means ``test_a_teammate_is_refused_administration`` proves the route
checks the caller before it does anything else.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path
from typing import Any

import pytest
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from openexecutive.agents import overrides as agent_overrides
from openexecutive.memory import episodic
from openexecutive.people import store as people_store

# (method, path) -> the smallest valid body, so the route is reached rather
# than refused by validation. Path parameters are filled with "1".
ADMIN: dict[tuple[str, str], dict[str, Any] | None] = {
    # The company simulator and client slots replace the whole company.
    ("POST", "/fixtures/snapshot"): {},
    ("POST", "/fixtures/reset"): {},
    ("POST", "/fixtures/unload"): {},
    ("POST", "/fixtures/{name}/load"): {},
    ("POST", "/fixtures/generate"): {},
    ("POST", "/fixtures"): {},
    ("DELETE", "/fixtures/{name}"): None,
    ("POST", "/clients"): {},
    ("POST", "/clients/generate"): {},
    ("POST", "/clients/save"): {},
    ("POST", "/clients/{slug}/activate"): {},
    ("PATCH", "/clients/{slug}"): {},
    ("DELETE", "/clients/{slug}"): None,
    # The agents and their voices.
    ("POST", "/agents/presets/{preset_id}"): None,
    ("PATCH", "/agents/{agent_id}"): {},
    ("DELETE", "/agents/{agent_id}/override"): None,
    ("POST", "/agents/{agent_id}/rollback/{history_id}"): None,
    ("PUT", "/personas/{slug}"): {"display_name": "Blunt", "body": "Talk bluntly."},
    ("POST", "/personas"): {"display_name": "Blunt", "body": "Talk bluntly."},
    ("POST", "/personas/{slug}/reset"): None,
    ("DELETE", "/personas/{slug}"): None,
    # Setup's saves and the company profile.
    ("POST", "/onboard/answer"): {"session_id": "1", "answer": "x"},
    ("POST", "/onboard/interview/commit"): {
        "session_id": "1",
        "profile": {"name": "Acme"},
        "people": [{"full_name": "Pat Principal", "is_principal": True}],
    },
    ("PATCH", "/company-profile"): {},
    # Company-wide memory.
    ("PATCH", "/memories/decisions/{decision_id}"): {},
    ("DELETE", "/memories/decisions/{decision_id}"): None,
    ("PATCH", "/memories/initiatives/{initiative_id}"): {},
    ("DELETE", "/memories/initiatives/{initiative_id}"): None,
    ("POST", "/memories/facts/{fact_id}/retire"): {},
    ("POST", "/memories/facts/{fact_id}/edit"): {"statement": "x"},
    # Company-wide settings.
    ("PUT", "/decisions/classes/meeting_scheduling"): {"mode": "propose"},
    ("POST", "/executive/resume"): None,
    ("PUT", "/executive/outside-content"): {"mode": "ask"},
    ("PUT", "/workspace"): {},
    # The People list. A request from a new sender is the principal's to
    # answer and reads as not found to anyone else.
    ("POST", "/people"): {"full_name": "New Person"},
    ("PATCH", "/people/{person_id}"): {},
    ("POST", "/people/{person_id}/archive"): None,
    ("POST", "/people/{person_id}/merge"): {"into_person_id": 2},
    ("POST", "/people/requests/{request_id}/approve"): {},
    ("POST", "/people/requests/{request_id}/decline"): None,
}

EVERYONE: frozenset[tuple[str, str]] = frozenset({
    ("POST", "/agents/{agent_id}/test"),
    ("POST", "/chat"), ("POST", "/chat/background"), ("POST", "/chat/stop"), ("POST", "/chat/away"),
    ("POST", "/chat/hand-over"), ("POST", "/chat/add"), ("POST", "/chat/upload"),
    ("POST", "/chat/transcribe"),
    # Each person's own work folder; the company's is the team's.
    ("DELETE", "/work-folder/{scope}/{name}"), ("POST", "/work-folder/{scope}"),
    ("PATCH", "/sessions/topics/{topic_id}"), ("POST", "/sessions/topic-areas/rename"),
    ("POST", "/sessions/topic-areas/ungroup"), ("POST", "/sessions/topics/{topic_id}/merge"),
    ("DELETE", "/sessions/topics/{topic_id}"), ("POST", "/sessions/{session_id:session}/typing"),
    ("POST", "/sessions/focus-areas"), ("PATCH", "/sessions/focus-areas/{topic_id}"),
    ("PATCH", "/sessions/{session_id:session}"), ("PUT", "/sessions/{session_id:session}/shares"),
    ("DELETE", "/sessions/{session_id:session}/shares/me"),
    ("POST", "/sessions/{session_id:session}/rewind"), ("DELETE", "/sessions/{session_id:session}"),
    ("POST", "/sessions/{session_id:session}/move"),
    ("POST", "/sessions/{session_id:session}/focus-offer/not-now"),
    ("POST", "/sessions/{session_id:session}/focus-offer/seen"),
    ("POST", "/sessions/moves/{move_id}/undo"),
    ("POST", "/sessions/{session_id:session}/messages/{message_id}/feedback"),
    # Setup's interview drafts; only its commit saves anything.
    ("POST", "/onboard/interview/start"), ("POST", "/onboard/interview/understand"),
    ("POST", "/onboard/interview/message"), ("POST", "/onboard/interview/revise"),
    ("DELETE", "/onboard/interview/{session_id}"), ("POST", "/onboard/interview/draft"),
    # Company documents, built-in knowledge, skills and review are everyone's.
    ("POST", "/documents"), ("POST", "/documents/sources/{source}/sync"),
    ("DELETE", "/documents/{filename}"),
    ("POST", "/documents/earlier/{entry_id}/put-back"), ("DELETE", "/documents/earlier/{entry_id}"),
    ("POST", "/knowledge/builtin"), ("PUT", "/knowledge/builtin/{domain}/{filename}"),
    ("DELETE", "/knowledge/builtin/{domain}/{filename}"), ("POST", "/knowledge/failures"),
    ("PUT", "/knowledge/failures/{domain}/{filename}"),
    ("DELETE", "/knowledge/failures/{domain}/{filename}"), ("POST", "/knowledge/search"),
    ("PATCH", "/review/items/{item_id}"), ("POST", "/review/bulk-approve"),
    ("POST", "/review/curate"), ("POST", "/review/items/{item_id}/annotations"),
    ("PATCH", "/review/annotations/{annotation_id}"),
    ("DELETE", "/review/annotations/{annotation_id}"),
    ("POST", "/knowledge/questions/{line_id}/answer"),
    ("POST", "/knowledge/questions/{line_id}/document"),
    ("POST", "/knowledge/questions/{line_id}/dismiss"),
    # Workflows and saved tools.
    ("POST", "/workflows/designer/start"), ("POST", "/workflows/designer/edit"),
    ("POST", "/workflows/designer/message"), ("POST", "/workflows/designer/draft"),
    ("DELETE", "/workflows/runs/{run_id}"), ("POST", "/workflows/runs/{run_id}/stop"),
    ("POST", "/workflows/runs/{run_id}/rerun"), ("POST", "/workflows/runs/{run_id}/decision"),
    ("POST", "/workflows/custom"), ("PUT", "/workflows/custom/{name}"),
    ("DELETE", "/workflows/custom/{name}"), ("DELETE", "/workflows/custom/{name}/targets"),
    ("POST", "/workflows/custom/{name}/save-edit"), ("POST", "/workflows/custom/{name}/activate"),
    ("POST", "/workflows/{name}/runs"), ("PUT", "/saved-tools/{name}"),
    ("POST", "/saved-tools/{name}/rollback"),
    ("POST", "/workflow-offers/{offer_id}/accept"), ("POST", "/workflow-offers/{offer_id}/dismiss"),
    # Evals are a test harness.
    ("POST", "/evals/scenarios"), ("PATCH", "/evals/scenarios/{scenario_id}"),
    ("DELETE", "/evals/scenarios/{scenario_id}"), ("DELETE", "/evals/runs/{run_id}"),
    ("POST", "/evals/runs/{run_id}/cancel"), ("POST", "/evals/runs"),
    # A person's own decisions, advice, notes, lessons and figures.
    ("POST", "/memories/decisions/{decision_id}/share"),
    ("POST", "/memories/initiatives/{initiative_id}/share"),
    ("PATCH", "/memories/advice/{advice_id}"), ("DELETE", "/memories/advice/{advice_id}"),
    ("DELETE", "/memories/people/{person_id}/conclusions/{conclusion_id}"),
    ("PUT", "/memories/history/settings"), ("PATCH", "/memories/history/{note_id}"),
    ("DELETE", "/memories/history/{note_id}"),
    ("POST", "/memories/history/{note_id}/forget-conversation"),
    ("DELETE", "/memories/reflection/lessons/{lesson_id}"),
    # A person's own skills (How I do things).
    ("PATCH", "/memories/skills/{skill_id}"), ("DELETE", "/memories/skills/{skill_id}"),
    ("POST", "/memories/skills/{skill_id}/undo"), ("POST", "/memories/skills/{skill_id}/bring-back"),
    # A person's own topic pages.
    ("PATCH", "/memories/topics/{page_id}"), ("DELETE", "/memories/topics/{page_id}"),
    ("PATCH", "/memories/topics/{page_id}/lines/{line_id}"),
    ("DELETE", "/memories/topics/{page_id}/lines/{line_id}"),
    ("DELETE", "/memories/reflection/misses/{miss_id}"),
    ("DELETE", "/memories/worked-out/{figure_id}"), ("PATCH", "/memories/worked-out/{figure_id}"),
    # Cards, approvals and the work in front of each person.
    ("POST", "/alerts/{alert_id}/ack"), ("POST", "/alerts/{alert_id}/snooze"),
    ("POST", "/alerts/{alert_id}/approve"), ("POST", "/alerts/{alert_id}/answer"),
    ("POST", "/alerts/bulk-ack"), ("POST", "/alerts/{alert_id}/reopen"),
    ("POST", "/alerts/{alert_id}/say"), ("POST", "/alerts/review"), ("POST", "/alerts/{alert_id}/seen"),
    ("POST", "/artifacts/{composite_id}/archive"), ("POST", "/artifacts/{composite_id}/restore"),
    ("POST", "/artifacts/{composite_id}/opened"),
    ("DELETE", "/artifacts/{composite_id}"), ("POST", "/artifacts/{composite_id}/share"),
    ("DELETE", "/artifacts/{composite_id}/share"),
    ("POST", "/artifacts/{composite_id}/people"), ("DELETE", "/artifacts/{composite_id}/people/{person_id}"),
    ("POST", "/decisions/{instance_id}/approve"), ("POST", "/decisions/{instance_id}/say"),
    ("PUT", "/decisions/{instance_id}/said"),
    ("POST", "/decisions/{instance_id}/reject"), ("POST", "/decisions/{instance_id}/cancel"),
    ("PUT", "/take-the-lead"), ("POST", "/take-the-lead/rules"),
    ("DELETE", "/take-the-lead/rules/{rule_id}"), ("POST", "/take-the-lead/learned"),
    ("DELETE", "/take-the-lead/learned/{allowed_id}"), ("POST", "/take-the-lead/jobs"),
    ("DELETE", "/take-the-lead/jobs/{job_id}"),
    ("POST", "/approvals/offers/let-go"), ("POST", "/approvals/offers/keep-asking"),
    ("POST", "/take-on/{key}/do"), ("POST", "/take-on/{key}/say"),
    ("POST", "/take-on/{key}/undo"), ("POST", "/take-on/{key}/hide"),
    ("DELETE", "/scheduled/{action_id}"),
    ("POST", "/today/watching/stop"), ("POST", "/today/right-now/dismiss"),
    ("POST", "/today/first-look/dismiss"), ("POST", "/today/first-look/forget"),
    ("POST", "/today/seen"), ("POST", "/today/dismiss"),
    ("POST", "/tasks"), ("PATCH", "/tasks/{task_id}"), ("POST", "/tasks/{task_id}/done"),
    ("POST", "/tasks/{task_id}/reopen"),
    # Act as me is each person's own.
    ("PUT", "/delegation"), ("PUT", "/delegation/inbox"), ("POST", "/delegation/inbox/check"),
    ("POST", "/delegation/mail/reply"), ("PUT", "/delegation/replies/{decision_id}/text"),
    ("PUT", "/delegation/drafts/{row_id}/text"), ("POST", "/delegation/drafts/{row_id}/change"),
    ("PUT", "/delegation/drafts/{row_id}/from"), ("POST", "/delegation/drafts/{row_id}/send"),
    ("DELETE", "/delegation/drafts/{row_id}"),
    ("PUT", "/delegation/replies/{decision_id}/recipients"),
    ("PUT", "/delegation/replies/{decision_id}/from"),
    ("POST", "/delegation/replies/{decision_id}/answer"),
    ("POST", "/delegation/replies/{decision_id}/change"),
    ("POST", "/delegation/replies/{decision_id}/undo"),
    ("POST", "/delegation/replies/{decision_id}/stop"),
    ("PUT", "/delegation/calendar"), ("PUT", "/delegation/disclosure"),
    ("PATCH", "/delegation/mailboxes/{mailbox_id}"), ("DELETE", "/delegation/mailboxes/{mailbox_id}"),
    ("PUT", "/delegation/training"), ("DELETE", "/delegation/learned/{allowed_id}"),
    ("PUT", "/delegation/reach"), ("POST", "/delegation/voice/learn"),
    ("POST", "/delegation/voice/signature"), ("POST", "/delegation/voice/describe"),
    ("PUT", "/delegation/voice"), ("DELETE", "/delegation/voice"),
    ("PUT", "/delegation/texts"), ("POST", "/delegation/texts/seen"),
    ("POST", "/delegation/texts/sends/{send_id}"), ("PUT", "/delegation/texts/booked/{send_id}"),
    ("DELETE", "/delegation/texts/booked/{send_id}"),
    # Departments, goals and OKRs are the whole team's.
    ("POST", "/departments"), ("DELETE", "/departments/{slug}"), ("PATCH", "/departments/{slug}"),
    ("POST", "/departments/{slug}/goals"), ("POST", "/goals"), ("PATCH", "/goals/{goal_id}"),
    ("DELETE", "/goals/{goal_id}"), ("PATCH", "/departments/{slug}/goals/{goal_id}"),
    ("DELETE", "/departments/{slug}/goals/{goal_id}"), ("POST", "/departments/{slug}/okrs"),
    ("PATCH", "/departments/{slug}/okrs/{okr_id}"), ("DELETE", "/departments/{slug}/okrs/{okr_id}"),
    # A person's own open loops, reply habits and working style; contacts.
    ("POST", "/people/{person_id}/open-loops"), ("POST", "/open-loops/{loop_id}/close"),
    ("POST", "/people/{person_id}/reply-habits/keep"),
    ("PUT", "/people/{person_id}/attunement"), ("DELETE", "/people/{person_id}/attunement"),
    ("PUT", "/contacts/keeper"), ("POST", "/contacts/changes/seen"),
    ("POST", "/contacts/changes/{change_id}/undo"),
    ("POST", "/contacts/changes/{change_id}/accept"),
    ("POST", "/contacts/changes/{change_id}/dismiss"),
    ("PUT", "/contacts/{person_id}/note"), ("DELETE", "/contacts/{person_id}/note"),
    # Pulling the brake only holds work; resuming is the principal's.
    ("POST", "/executive/pause"),
    ("PUT", "/notifications/settings"),
    ("POST", "/watchlist/describe"), ("POST", "/watchlist"), ("PATCH", "/watchlist/{slug}"),
    ("DELETE", "/watchlist/{slug}"), ("POST", "/watchlist/{slug}/approve"),
    ("POST", "/watchlist/{slug}/decline"),
    ("POST", "/browser/steps/{step_id}"), ("POST", "/browser/hand-over/{handover_id}"),
    ("POST", "/browser/hand-over/{handover_id}/fill"),
    ("POST", "/browser/hand-over/{handover_id}/pick"),
    ("POST", "/browser/hand-over/{handover_id}/show"),
    ("POST", "/audit/log"),
    # Webhooks verify their own callers.
    ("POST", "/webhook/google-chat"), ("POST", "/webhook/telegram"), ("POST", "/webhook/slack"),
})

_WRITES = frozenset({"POST", "PUT", "PATCH", "DELETE"})
TEAMMATE = {"x-caller-email": "tia@example.com"}


@pytest.fixture()
def app(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Any:
    db = tmp_path / "episodic.db"
    monkeypatch.setattr(episodic, "DB_PATH", db)
    monkeypatch.setattr(people_store, "DB_PATH", db)
    monkeypatch.setattr(agent_overrides, "DB_PATH", tmp_path / "agents.db")
    agent_overrides.invalidate_cache()
    monkeypatch.setenv("COMPANY_PROFILE_PATH", str(tmp_path / "company" / "profile.yaml"))
    monkeypatch.setenv("VECTOR_STORE_PATH", str(tmp_path / "chroma"))
    monkeypatch.setattr("openexecutive.audit.log_event", lambda *a, **k: None)
    episodic.initialize_db(db)
    people_store.initialize_db(db)
    people_store.upsert_person(full_name="Pat Principal", is_principal=True, email="ceo@example.com")
    people_store.upsert_person(full_name="Tia Teammate", email="tia@example.com")
    from openexecutive.api.main import create_app

    return create_app()


def _write_routes(app: Any) -> set[tuple[str, str]]:
    return {
        (method, route.path)
        for route in app.routes
        if isinstance(route, APIRoute)
        for method in route.methods & _WRITES
    }


def test_every_write_route_is_classified(app: Any) -> None:
    routes = _write_routes(app)
    assert not set(ADMIN) & EVERYONE
    unlisted = sorted(routes - set(ADMIN) - EVERYONE)
    assert not unlisted, (
        "Say whether each new write route is administration (ADMIN, with a body) "
        f"or everyone's (EVERYONE): {unlisted}"
    )
    gone = sorted((set(ADMIN) | EVERYONE) - routes)
    assert not gone, f"Listed routes that no longer exist: {gone}"


@pytest.mark.parametrize(("method", "path"), sorted(ADMIN))
def test_a_teammate_is_refused_administration(app: Any, method: str, path: str) -> None:
    client = TestClient(app)
    body = ADMIN[(method, path)]
    if body is not None and "session_id" in body:
        # Setup's saves look their session up first: the teammate's own.
        start = "/onboard/start" if path == "/onboard/answer" else "/onboard/interview/start"
        started = client.request("GET" if path == "/onboard/answer" else "POST", start, headers=TEAMMATE)
        body = {**body, "session_id": started.json()["session_id"]}
    url = re.sub(r"\{[^}]+\}", "1", path)
    res = client.request(method, url, json=body, headers=TEAMMATE)
    # 404 only where the route answers a refused caller as if the item did
    # not exist (a new sender's request is the principal's alone).
    allowed = {403, 404} if path.startswith("/people/requests/") else {403}
    assert res.status_code in allowed, f"{method} {path} answered a teammate {res.status_code}: {res.text[:200]}"


def test_the_principal_is_let_through(app: Any) -> None:
    # The refusals above come from the routes, not from something that turns
    # every request away: the principal gets through the same way.
    client = TestClient(app)
    principal = {"x-caller-email": "ceo@example.com"}
    assert client.put("/workspace", json={}, headers=principal).status_code == 200
    assert client.patch("/agents/cso", json={"role": "Strategy"}, headers=principal).status_code == 200


def _seed_profile(tmp_path: Path) -> Path:
    path = tmp_path / "company" / "profile.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("name: Acme\n")
    return path


def test_the_principal_saves_the_company_profile(app: Any, tmp_path: Path) -> None:
    path = _seed_profile(tmp_path)
    client = TestClient(app)
    principal = {"x-caller-email": "ceo@example.com"}
    res = client.patch("/company-profile", json={"mission": "Ship it"}, headers=principal)
    assert res.status_code == 200, res.text
    assert "Ship it" in path.read_text()
    # The page shows its editors to the principal and hides them from a teammate.
    assert client.get("/people/me", headers=principal).json()["can_administer"] is True
    assert client.get("/people/me", headers={"x-caller-email": "tia@example.com"}).json()[
        "can_administer"
    ] is False


def test_anyone_saves_the_company_profile_before_a_principal_exists(
    app: Any, tmp_path: Path
) -> None:
    path = _seed_profile(tmp_path)
    with sqlite3.connect(tmp_path / "episodic.db") as conn:
        conn.execute("UPDATE people SET is_principal = 0")
    client = TestClient(app)
    teammate = {"x-caller-email": "tia@example.com"}
    assert client.get("/people/me", headers=teammate).json()["can_administer"] is True
    res = client.patch("/company-profile", json={"mission": "First setup"}, headers=teammate)
    assert res.status_code == 200, res.text
    assert "First setup" in path.read_text()
