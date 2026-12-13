"""What an Approve card shows of the step it holds, in plain words.

A held step keeps the exact call (``payload["input"]``) so Approve does just
that. The card shows the person what it does instead: a plain label for each
field, a file's kind and size in place of its bytes, a link in place of a
Drive id, and none of the plumbing (the Executive's own account, a checksum,
a mail thread id). Every place a card is drawn reads this: the web card on
Today and in the chat (``department_gate.hold``, ``api.routes.decisions``) and
the card in a chat app (``integrations.channel_cards``).
"""
from __future__ import annotations

import contextlib
import json
import re
from collections.abc import Callable
from datetime import datetime, tzinfo
from typing import Any

from openexecutive.memory import workspace_settings

# A served payload keeps a field's value up to this long; longer (a file's
# bytes) is left out of what the page downloads. Approve reads the stored row.
SERVED_MAX = 20_000
# The detail that quotes the other side on a reply's card: their words, so a
# page that prints details as lines sets them apart (``channel_cards``).
THEY_WROTE = "They wrote"
# The texts that came in that conversation after a reply was held (the
# other side's and the person's own): the reply never saw them.
SINCE_THEN = "Since then"
# A card's yes button says the step's own verb where it has a plain one, else
# "Do it"; its no is always "Skip" (``yes_word``).
YES = "Do it"
NO = "Skip"
# How a step's line opens (``take_the_lead.summarize``: "Email Leo Park",
# "Call Dana Ruiz") and the word its button says.
_YES_BY_ORDER: tuple[tuple[str, str], ...] = (
    ("Send", "Send"), ("Email", "Send"), ("Text", "Send"), ("Message", "Send"), ("Reply", "Send"),
    ("Forward", "Send"), ("Post", "Send"), ("Call", "Call"), ("Open", "Open it"), ("Book", "Book it"),
)

# A tool named for a send ("send_email") is one, whatever app it is in; one
# named "post_journal_entry" or "open_position" may be anything.
_PLAIN_SENDS = frozenset({"Send", "Email", "Reply"})

# Who a Google Workspace call runs as: always the Executive's own account,
# which the gateway checks (``_check_acting_account``). For any other app it
# may pick the mailbox, so it is shown.
_GOOGLE_ACCOUNT = frozenset({"user_google_email", "user_email", "account", "account_id", "acting_account"})
# Plumbing: checksums, a file's type (shown with its size), and the ids a
# reply or a draft threads on (``_REFS``, shown only when nothing else is).
_HIDDEN = frozenset({
    "base64_sha256", "sha256", "content_sha256", "checksum",
    "content_mime_type", "mime_type", "mimetype", "content_type",
    "thread_id", "message_id", "in_reply_to", "references", "draft_id", "idempotency_key",
    "request_id", "supports_all_drives",
    # How sure the model was, and whether the owner is invited: not what it does.
    "confidence", "include_principal",
})
# A browser step's own plumbing: where on the page it clicks or the number
# its last look gave the element (the title names the element in words), and
# its line for what it is doing, which is in the card's title.
_BROWSER_PLUMBING = frozenset({"x", "y", "ref", "doing"})
# An event's times, shown as one "When" in the company's time zone.
_STARTS = ("start", "start_time")
_ENDS = ("end", "end_time")
# Who a meeting is with, by their People entry.
_PEOPLE_IDS = frozenset({"attendee_person_ids", "person_ids", "participant_person_ids"})
# One person, by their People entry: the field's label says who they are
# to the step. Any other ``*person_id`` reads "Who".
_PERSON_LABELS: dict[str, str] = {
    "owner_person_id": "Owner", "assigned_to_person_id": "Assigned to", "for_person_id": "For",
    "reports_to_person_id": "Reports to",
}
_REFS = frozenset({"thread_id", "message_id", "in_reply_to", "references", "draft_id"})
# Shown only when not the default: an event on another calendar, a file in
# a shared drive.
_SHOWN_UNLESS_DEFAULT: dict[str, frozenset[str]] = {
    "calendar_id": frozenset({"primary"}), "drive_id": frozenset({"root", "my-drive"}),
}

_LABELS: dict[str, str] = {
    "to": "To", "cc": "Cc", "bcc": "Bcc", "subject": "Subject",
    "body": "Message", "text": "Message", "message": "Message", "html_body": "Message",
    "file_name": "File name", "filename": "File name", "name": "Name", "title": "Title",
    "folder_id": "Folder", "parent_folder_id": "Folder", "parent_id": "Folder", "parents": "Folder",
    "file_id": "File", "document_id": "Doc", "spreadsheet_id": "Sheet",
    "presentation_id": "Slides",
    "start": "Start", "end": "End", "start_time": "Start", "end_time": "End",
    "attendees": "Guests", "description": "Description", "location": "Where",
    "attachments": "Attachments", "content": "Content",
    "query": "Looking for", "q": "Looking for",
}
# How many results a look-up asks for, and which page: how, not what.
_LOOK_PLUMBING = frozenset({"page_size", "page_token", "include_headers", "max_results", "include_spam_trash"})
# A mail search's groups of addresses it leaves out ("-{from:a to:a}").
_LEFT_OUT = re.compile(r"\s*-\{[^{}]*\}")
_ADDRESS = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")

# A Google Sheets or Docs call's own fields; another app's "range" or
# "start_index" may mean something else (a quarter, a page offset).
_GOOGLE_LABELS: dict[str, str] = {
    "range_name": "Cells", "range": "Cells", "a1_range": "Cells", "values": "Values",
    "find_text": "Find", "replace_text": "Replace with",
    "start_index": "From character", "end_index": "To character", "text": "Text",
}

_FOLDER_KEYS = frozenset({"folder_id", "parent_folder_id", "parent_id", "parents"})
_FILE_KEYS = frozenset({"file_id", "document_id", "spreadsheet_id", "presentation_id"})
# What a Drive link opens, for its text when the file's name isn't known.
_OPENS: dict[str, str] = {
    "spreadsheet_id": "Open the sheet", "document_id": "Open the doc",
    "presentation_id": "Open the slides", "file_id": "Open the file",
}
# A sheet's cells ("Sheet1!A1:F13", "'Q4 Plan'!A:G", "B2").
_RANGE_KEYS = frozenset({"range_name", "range", "a1_range"})
_CELLS = re.compile(r"^(?P<c1>[A-Z]{1,3})?(?P<r1>\d+)?(?::(?P<c2>[A-Z]{1,3})?(?P<r2>\d+)?)?$")

_KINDS: dict[str, str] = {
    "pdf": "PDF", "doc": "Word", "docx": "Word", "xls": "Excel", "xlsx": "Excel", "csv": "CSV",
    "ppt": "PowerPoint", "pptx": "PowerPoint", "png": "Image", "jpg": "Image", "jpeg": "Image",
    "gif": "Image", "webp": "Image", "txt": "Text", "zip": "Zip", "mp3": "Audio", "m4a": "Audio",
    "wav": "Audio", "mp4": "Video", "mov": "Video",
}
_MIME_KINDS: dict[str, str] = {
    "application/pdf": "PDF", "text/csv": "CSV", "text/plain": "Text", "application/zip": "Zip",
}

# Our own steps that never wait on a card: they read, or they are the
# Executive's own record-keeping in a pass no one asked in (a review's
# grades, a check's verdict), or they only pass another step on (a
# connected app's call, a tool group's). Every other own step has card
# words: a plain title (``take_the_lead.summarize``) and a plain label, or
# none, for each of its fields (``OWN_FIELDS``). A test checks both, so a
# new step or field never shows on a card as its raw name.
NO_CARD_TOOLS: set[str] = {
    # Reads and look-ups.
    "ask_about_person", "ask_clarifying_question", "consult_specialist", "find_alerts", "find_in_app",
    "get_artifact", "list_artifacts", "list_department_goals", "list_followups", "list_my_activity",
    "list_open_loops", "list_people", "list_saved_tools", "list_watchlist", "list_workflows", "look_up",
    "lookup_person", "my_calendar", "my_email_awaiting_reply", "my_email_read_before", "open_in_app",
    "open_skill", "read_my_email", "read_my_email_attachment", "read_texts", "read_user_guide", "recall",
    "recall_history", "search_available_tools", "search_knowledge", "search_my_email", "search_past_chats",
    "search_tools", "what_came_in", "show_progress",
    "browser_look", "browser_tabs", "browser_scroll", "browser_switch_tab", "browser_show_page",
    "browser_point", "browser_hand_over",
    # Which goal or standing job the next steps are for: a note to itself.
    "for_goal", "for_standing_job",
    # Another step, passed on: its own card words show.
    "call_tool", "use_tool",
    # A pass's own answers, read by the code that asked for them.
    "classify_email", "compose_reply", "emit_alert_decision", "emit_alert_reviews", "emit_company_draft",
    "emit_fixture", "emit_query_results", "emit_relevance", "emit_research_findings", "emit_workflow_draft",
    "grade_turns", "keep_skill", "learn_lesson", "learn_reply_style", "learn_writing_style", "note_emails",
    "propose_clusters", "raise_in_brief", "record_claim_check", "record_first_look", "record_rewrite_check", "record_followup_decision",
    "record_notes", "record_open_loops", "record_signature", "record_voice_profile", "record_working_style",
    "report_content_check", "report_email_check", "report_understanding", "rewrite_reply", "update_topics",
}

# Each field of our own steps as its card shows it: a plain label, or None
# to leave it off (how it's done, not what it does). Fields every step
# shares (``_LABELS``), and people, departments and goals by number
# (``_own_ref``), need no line here.
OWN_FIELDS: dict[str, dict[str, str | None]] = {
    "ack_alert": {"status": "Mark it"},
    "add_watchlist_entry": {
        "slug": None, "signal_type": "Kind", "target": "Watching", "display_label": "Name", "trigger": "Tell you when",
        "cadence": "How often", "route_to_specialist": None, "mode": "Mode", "notes": "Notes",
        "quiet_by": "Quiet by",
    },
    "answer_card": {"reply": "Reply", "answer": "Answer", "allow": "Allow"},
    "assign_open_loop": {"task": "Task", "due_date": "Due"},
    "browser_click": {},
    "browser_click_at": {},
    "browser_type": {"submit": "Then press Enter"},
    "browser_select": {"option": "Pick"},
    "browser_key": {"key": "Key"},
    "browser_navigate": {"url": "Page"},
    "browser_open_tab": {"url": "Page", "new_window": "In a new window"},
    "cancel_followup": {"booking": "Follow-up"},
    "close_open_loop": {"reason": "Why"},
    "create_alert": {
        "source": None, "from_address": "From", "department": "Department", "needs": "Needs",
        "question": "Question", "choices": "Answers", "joins_card": None,
    },
    "create_calendar_event": {"add_video_link": "Video link"},
    "create_goal": {
        "area": "Area", "key_result": "Goal", "target": "Target", "period_type": None, "period_value": "Period",
        "current": "Now at", "status": "Status", "rationale": "Why",
    },
    "create_instant_meeting": {"duration_minutes": "Minutes"},
    "do_in_app": {"action": "Change", "id": None, "value": "To"},
    "draft_artifact": {
        "format": None, "document": "Document", "sheets": "Sheets", "url": "Link", "link_label": None,
        "why_interesting": "Why", "source_urls": "Sources", "supersedes": None, "severity": None,
    },
    "draft_workflow": {"definition": "Steps"},
    "forget_fact": {"about": "About", "rationale": "Why", "source_quote": "You said"},
    "ghostwrite_email": {
        "intent": "What to write", "find": "Reply to", "reply_all": "Reply to all", "forward": "Forward",
        "files": "Attach", "drive_files": "Attach from Drive", "replaces": None, "mailbox": "From mailbox",
    },
    "keep_figure": {"figure": "Figure", "source": "From", "as_of": "As of", "life": "Good for"},
    "leave_out_of_brief": {"item": "Leave out", "source_quote": "You said"},
    "load_mcp_server": {"url": "App address"},
    "mark_draft_sent": {},
    "move_followup": {"booking": "Follow-up"},
    "propose_actions": {"why": "Why", "actions": "Steps"},
    "propose_form_values": {"fields": "Fill in", "rationale": "Why"},
    "propose_watch": {
        "slug": None, "signal_type": "Kind", "target": "Watching", "grounding_entity": None, "rationale": "Why",
        "finding_index": None, "certainty": None, "display_label": "Name", "card_line": None,
        "trigger": "Tell you when", "route_to_specialist": None,
    },
    "read_document": {"path": "File", "file": "File", "pages": "Pages"},
    "read_web_page": {"url": "Page"},
    "record_contact_note": {"note": "Note", "topics": "Topics"},
    "record_decision_outcome": {"outcome": "Outcome", "rationale": "Why"},
    "remember_fact": {
        "about_me": "About you", "decision": "Decision", "department": "Department", "statement": "Remember",
        "previous_value": "Was", "source_quote": "You said",
        # Its working is written into the statement the card shows.
        "worked_out": None,
    },
    "remind_me": {"when": "When"},
    "remove_watchlist_entry": {"slug": "Watch", "reason": "Why"},
    "reopen_open_loop": {},
    "resolve_roster_request": {"decision": "Answer", "full_name": "Name", "kind": "Kind", "role": "Role"},
    "run_executive_research": {"note": "Look into"},
    "run_python_job": {
        "code": "Script", "tool": "Saved script", "inputs": "Inputs", "files": "Files",
        "attachment_files": "Attachments", "knowledge_files": "Company files", "text_files": "Text files",
        "work_files": "Work files", "keep_in_work_folder": "Keep in work folder", "save_as": "Save as",
        "label": None,
    },
    "run_script": {"script": "Script", "save_as": "Save as", "tool": "Saved script", "inputs": "Inputs"},
    "run_workflow": {"workflow": "Workflow", "inputs": "Inputs"},
    "save_file": {"file": "File", "folder": "Folder"},
    "save_my_email_attachment": {"index": None, "mailbox": "Mailbox"},
    "save_workflow": {"definition": "Steps", "confirm_token": None, "overwrite": "Replace the saved one"},
    "schedule_followup": {
        "channel": None, "channel_ref": None, "intent": None, "repeat": None, "until": None, "department": None,
        "required_scope": None,
    },
    "send_company_broadcast": {"integration": None},
    "send_department_message": {"integration": None},
    "send_text": {"me": None, "at": "When"},
    "set_department_head": {},
    "suggest_workflow": {
        "workflow_name": "Workflow", "run_at": "When", "channel": None, "channel_ref": None, "reason": "Why",
        "prefilled_inputs": "Inputs",
    },
    "tune_watchlist_entry": {
        "slug": "Watch", "enabled": "On", "mode": "Mode", "cadence": "How often", "trigger": "Tell you when",
        "quiet_by": "Quiet by", "notes": "Notes",
    },
    "update_company_profile": {
        "field": "Part of the profile", "operation": "Change", "value": "To", "metric": "Figure",
        "source_quote": "You said",
    },
    "update_department_goal": {"status": "Status", "current": "Now at", "rationale": "Why"},
    "update_open_loop": {"task": "Task", "notes": "Notes", "status": "Status", "due_date": "Due"},
    "update_reply_card": {"note": "Note", "files": "Files", "send_from": "Send from", "choices": "Answers"},
    "upsert_person": {
        "full_name": "Name", "kind": "Kind", "role": "Role", "company": "Company", "relationship": "Relationship",
        "department_slugs": "Departments", "email": "Email", "email_aliases": "Other emails", "details": "Details",
        "preferred_channel": "Reach them by", "authority_scopes": "Can decide on",
        "response_sla_hours": "Answers within (hours)", "on_leave_until": "On leave until",
    },
}
# How a field of a step defined elsewhere reads ("(407) 864-4111" for a
# phone number), by step and field (``card_words``).
_OWN_FORMATS: dict[str, dict[str, Callable[[Any], str]]] = {}


def card_words(
    tool: str, *, title: str = "", fields: dict[str, str | None] | None = None,
    formats: dict[str, Callable[[Any], str]] | None = None,
) -> None:
    """Give a step defined outside this package its card words: its plain
    title, its fields' labels (None leaves a field off) and how a field's
    value reads, added to what it has. Call it where the step is defined,
    beside its schema."""
    from openexecutive.orchestrator.outside_content import STEP_WORDS

    if title:
        STEP_WORDS[tool] = title
    if fields:
        OWN_FIELDS.setdefault(tool, {}).update({k.strip().lower(): v for k, v in fields.items()})
    if formats:
        _OWN_FORMATS.setdefault(tool, {}).update({k.strip().lower(): f for k, f in formats.items()})


def no_card(*tools: str) -> None:
    """Mark steps defined outside this package as ones that never wait on a
    card (``NO_CARD_TOOLS``): they read, or are a pass's own record-keeping."""
    NO_CARD_TOOLS.update(tools)


# What a browser step says it is doing, under its title.
_WHAT_FOR = "What for"
# A follow-up's way of reaching someone, as its line says it.
_FOLLOWUP_VERBS: dict[str, str] = {
    "email": "email {who}", "slack_dm": "message {who} on Slack", "telegram": "message {who} on Telegram",
    "discord_dm": "message {who} on Discord", "chat": "tell {who} in the chat",
}


def own_field(tool: str, key: str) -> tuple[bool, str | None]:
    """How the card shows one field of our own step: (known, label), the
    label None for a field it leaves off. Not known: the field has no card
    words, and would show as its raw name."""
    norm = key.strip().lower()
    fields = OWN_FIELDS.get(tool, {})
    if norm in fields:
        return True, fields[norm]
    if norm in _LABELS:
        return True, _LABELS[norm]
    if norm in _HIDDEN or (tool.startswith("browser_") and norm in _BROWSER_PLUMBING):
        return True, None
    return False, None


def _followup_to(channel: str, ref: str) -> str:
    """Who a follow-up goes to: the person that address or app id belongs
    to, by name, else the address or id as it is."""
    if channel not in ("email", "slack_dm", "telegram", "discord_dm"):
        return ""
    try:
        from openexecutive.people import store as people

        person = people.find_person_by_channel_ref(channel, ref, include_contacts=True)
    except Exception:
        person = None
    if person is not None and person.full_name:
        return person.full_name
    # Not someone on People: the address or id itself, so the approver
    # sees exactly where it goes.
    return ref.split("|", 1)[0].strip() if channel == "email" else ref.strip()


def _only_looks(tool: str) -> bool:
    """Whether a connected app's step only reads (fails closed)."""
    try:
        from openexecutive.orchestrator.take_the_lead import mcp_tool_acts

        return not mcp_tool_acts(tool)
    except Exception:
        return False


def _repeat_words(repeat: Any) -> str:
    """How often a follow-up repeats, in words: "every day", "every 15
    minutes", "every hour"; "again" for a repeat it can't read; "" for none."""
    spec = str(repeat or "").strip().lower()
    if not spec:
        return ""
    try:
        from openexecutive.departments.cadence import every_minutes, every_words

        step = every_minutes(spec)
        if step is not None:
            return every_words(step)
    except Exception:
        pass
    kind = spec.split("@", 1)[0]
    return {"daily": "every day", "weekly": "every week", "monthly": "every month", "quarterly": "every quarter"}.get(
        kind, "again"
    )


_CHANNEL_APPS = {"slack_dm": "Slack", "telegram": "Telegram", "discord_dm": "Discord", "chat": "this chat"}


def _send_to(tool_input: dict[str, Any]) -> str:
    """Who a message goes to, by name where they are on People, else the
    address or id itself, with the app it goes through: "Dana Ruiz on
    Slack", "investor@fund.example"."""
    channel = str(tool_input.get("channel") or "").strip().lower()
    ref = " ".join(str(tool_input.get("channel_ref") or "").split())[:120]
    if not ref:
        return ""
    who = _followup_to(channel, ref) or ref
    app = _CHANNEL_APPS.get(channel, "")
    return f"{who} on {app}" if app and app != "this chat" else who


def _followup_lines(tool_input: dict[str, Any]) -> list[dict[str, Any]]:
    """A follow-up in one sentence of what will happen, then what it says:
    "On Dec 14, 9:00 AM I'll email rufus@co.example." and the reminder.
    Never the raw fields it is set with."""
    from openexecutive.orchestrator.take_the_lead import _when_words

    at = _when_words(tool_input.get("run_at"))
    channel = str(tool_input.get("channel") or "").strip().lower()
    ref = " ".join(str(tool_input.get("channel_ref") or "").split())[:120]
    verb = _FOLLOWUP_VERBS.get(channel, "remind {who}")
    # Who it reaches is who it's sent to (channel_ref); whom it's assigned
    # to only names it when it goes nowhere else.
    who = _followup_to(channel, ref) if ref else ""
    assigned = tool_input.get("assigned_to_person_id")
    if not who and assigned not in (None, ""):
        who = _names(assigned) or ""
    if not who and tool_input.get("department"):
        who = f"the {_department(tool_input.get('department'))} department"
    if channel == "chat":
        line = "I'll come back to it in this chat"
    else:
        line = "I'll " + verb.format(who=who or "you")
    often = _repeat_words(tool_input.get("repeat"))
    until = _when_words(tool_input.get("until")) if tool_input.get("until") else ""
    # The same day as the first one: only the time it stops.
    day, _, hour = until.partition(", ")
    if hour and at.startswith(day + ","):
        until = hour
    sentence = f"On {at} {line}" if at else line[:1].upper() + line[1:]
    if often:
        sentence += f", then {often}" + (f" until {until}" if until else "")
    out: list[dict[str, Any]] = [{"field": "What I'll do", "value": sentence + "."}]
    intent = " ".join(str(tool_input.get("intent") or "").split())
    if intent:
        out.append({"field": "What it says", "value": intent})
    return out


def _post_lines(tool: str, tool_input: dict[str, Any]) -> list[dict[str, Any]]:
    """A post to a team room: which room, who reads it there, then the
    message. The app it goes through is in the title, never its raw name."""
    from openexecutive.orchestrator import take_the_lead

    out: list[dict[str, Any]] = []
    room = take_the_lead._google_chat_space_named(tool, tool_input) if tool_input.get("integration") == "google_chat" else ""
    if tool == "send_department_message":
        slug = str(tool_input.get("department_slug") or "").strip()
        out.append({"field": "Room", "value": room or f"The {_department(slug)} room"})
        readers = department_people(slug)
        if readers:
            out.append({"field": "Who reads it", "value": readers})
    else:
        out.append({"field": "Room", "value": room or "The company's room for everyone"})
    text = tool_input.get("text")
    if isinstance(text, str) and text.strip():
        out.append({"field": "Message", "value": text})
    return out


def department_people(slug: str, *, most: int = 8) -> str:
    """Who is in a department, by name ("Dana Ruiz, Leo Park and 3 more"),
    whoever runs it first; "" when no one is or it can't be read."""
    try:
        from openexecutive.departments.store import get_department
        from openexecutive.people.store import list_people

        dept = get_department(slug)
        head = getattr(getattr(dept, "config", None), "head_person_id", None)
        people = [p for p in list_people() if slug in (p.department_slugs or [])]
    except Exception:
        return ""
    people.sort(key=lambda p: p.id != head)
    names = [p.full_name or p.email or "" for p in people]
    names = [n for n in names if n]
    if not names:
        return ""
    shown = names[:most]
    rest = len(names) - len(shown)
    if rest:
        return f"{', '.join(shown)} and {rest} more"
    return shown[0] if len(shown) == 1 else f"{', '.join(shown[:-1])} and {shown[-1]}"


# Steps whose card says what will happen in its own lines, not field by field.
_OWN_LINES = {
    "schedule_followup": lambda tool, tool_input: _followup_lines(tool_input),
    "send_department_message": _post_lines,
    "send_company_broadcast": _post_lines,
}


_BASE64 = re.compile(r"[A-Za-z0-9+/_\-\r\n]+={0,2}")
_DRIVE_ID = re.compile(r"^[A-Za-z0-9_\-]{10,}$")


def _is_bytes(key: str, value: Any) -> bool:
    """Whether ``value`` is a file's bytes (base64), not words to read."""
    # Only what reads as base64 all through: words under a key like "data"
    # are shown, since Approve sends them.
    if not isinstance(value, str) or len(value) < 64 or not _BASE64.fullmatch(value):
        return False
    if "base64" in key.lower() or key.lower() in {"data", "file_data", "file_content", "bytes", "blob"}:
        return True
    return len(value) > 1000


def _size(value: str) -> str:
    raw = len(value.replace("\n", "").replace("\r", "")) * 3 // 4
    if raw >= 1024 * 1024:
        return f"{raw / (1024 * 1024):.1f} MB"
    if raw >= 1024:
        return f"{round(raw / 1024)} KB"
    return f"{raw} bytes"


def _kind(tool_input: dict[str, Any]) -> str:
    for key in ("content_mime_type", "mime_type", "mimetype", "content_type"):
        mime = tool_input.get(key)
        if isinstance(mime, str) and mime:
            mime = mime.split(";")[0].strip().lower()
            if mime in _MIME_KINDS:
                return _MIME_KINDS[mime]
            if mime.startswith("image/"):
                return "Image"
            if "spreadsheet" in mime or "excel" in mime:
                return "Excel"
            if "word" in mime:
                return "Word"
    for key in ("file_name", "filename", "name", "title"):
        name = tool_input.get(key)
        if isinstance(name, str) and "." in name:
            ext = name.rsplit(".", 1)[-1].lower()
            if ext in _KINDS:
                return _KINDS[ext]
    return ""


def _label(key: str) -> str:
    norm = key.strip().lower()
    if norm in _LABELS:
        return _LABELS[norm]
    words = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", key).replace("_", " ").replace("-", " ").split()
    return " ".join(words).capitalize() or key


def _scalar(value: Any) -> bool:
    return value is None or isinstance(value, (str, int, float, bool))


def _word(value: Any) -> str:
    if isinstance(value, bool):
        return "Yes" if value else "No"
    return "" if value is None else str(value)


def _lines(value: Any, indent: str = "") -> list[str]:
    """A value with parts (a record, a list of edits) as indented
    "Name: value" lines, never brackets."""
    if _scalar(value):
        return [f"{indent}{_flat(_word(value))}"]
    if isinstance(value, dict):
        out: list[str] = []
        for key, item in value.items():
            if item is None or item == "" or item == [] or item == {}:
                # Often the point of the call (clear a field, replace with
                # nothing): Approve sends it, so the card says so.
                out.append(f"{indent}{_label(str(key))}: (empty)")
                continue
            if _scalar(item) or (isinstance(item, list) and all(_scalar(v) for v in item)):
                out.append(f"{indent}{_label(str(key))}: {_flat(_text(item))}")
            else:
                out.append(f"{indent}{_label(str(key))}:")
                out.extend(_lines(item, indent + "  "))
        return out
    if isinstance(value, (list, tuple)):
        out = []
        for item in value:
            sub = _lines(item, indent + "  ")
            if sub:
                out.append(f"{indent}- {sub[0][len(indent) + 2:]}")
                out.extend(sub[1:])
            else:
                out.append(f"{indent}- (empty)")
        return out
    return [f"{indent}{value}"]


def _flat(text: str) -> str:
    """A value inside a record on one line: a line break in it would read
    as another field or item."""
    return text.replace("\r\n", " ⏎ ").replace("\n", " ⏎ ").replace("\r", " ⏎ ")


def _text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if _scalar(value):
        return _word(value)
    if isinstance(value, list) and all(_scalar(v) for v in value):
        return ", ".join(_word(v) for v in value)
    return "\n".join(_lines(value))


def _grid(value: Any) -> list[list[str]] | None:
    """Rows of cells (a sheet's values), as text, or None when ``value``
    isn't rows. A JSON string of rows counts: some apps take it that way."""
    if isinstance(value, str) and value.lstrip().startswith("[["):
        try:
            value = json.loads(value)
        except (ValueError, RecursionError):
            return None
    if not isinstance(value, list) or not value:
        return None
    if not all(isinstance(row, list) and all(_scalar(c) for c in row) for row in value):
        return None
    # A cell shows what the sheet will hold: True is TRUE there, not "Yes".
    return [["TRUE" if c is True else "FALSE" if c is False else _word(c) for c in row] for row in value]


def _rows_text(rows: list[list[str]]) -> str:
    """The rows as plain lines, for where a table can't be drawn (a chat
    app): every cell, so Approve does what the card shows."""
    count = f"{len(rows)} row{'' if len(rows) == 1 else 's'}"
    return "\n".join([count, *(" | ".join(map(_cell, row)) for row in rows)])


def _cell(text: str) -> str:
    """One cell on one line: a "|" or a line break inside it would read as
    another cell or row."""
    return _flat(text.replace("|", "\\|"))


def cells(text: str) -> str:
    """A sheet range in words, with the range as written after it:
    "Sheet1!A1:F13" is "Sheet1, rows 1 to 13, columns A to F (A1:F13)";
    "A2:C" is "rows 2 to the end, columns A to C (A2:C)". A range it can't
    read whole (a named range, "A:F10") is shown as written."""
    raw = text.strip()
    tab, _, area = raw.rpartition("!")
    tab = tab.strip()
    if len(tab) >= 2 and tab[0] == tab[-1] == "'":
        tab = tab[1:-1].replace("''", "'")
    area = area.strip()
    found = _CELLS.fullmatch(area) if area else None
    if found is None:
        return raw
    c1, r1, c2, r2 = found["c1"], found["r1"], found["c2"], found["r2"]
    ranged = ":" in area
    words = ""
    if not ranged:
        words = f"cell {c1}{r1}" if c1 and r1 else ""
    elif c1 and r1 and c2 and r2:
        rows = f"row {r1}" if r1 == r2 else f"rows {r1} to {r2}"
        cols = f"column {c1}" if c1 == c2 else f"columns {c1} to {c2}"
        words = f"{rows}, {cols}"
    elif c1 and r1 and c2 and not r2:
        cols = f"column {c1}" if c1 == c2 else f"columns {c1} to {c2}"
        words = f"rows {r1} to the end, {cols}"
    elif c1 and c2 and not r1 and not r2:
        words = f"all rows, {'column ' + c1 if c1 == c2 else f'columns {c1} to {c2}'}"
    elif r1 and r2 and not c1 and not c2:
        words = f"{'row ' + r1 if r1 == r2 else f'rows {r1} to {r2}'}, all columns"
    if not words:
        return raw
    shown = f"{tab}, {words} ({area})" if tab else f"{words} ({area})"
    return shown[:1].upper() + shown[1:]


def _drive_link(key: str, value: Any) -> str | None:
    ident = value[0] if isinstance(value, list) and len(value) == 1 else value
    if not isinstance(ident, str) or not _DRIVE_ID.match(ident):
        return None
    if key in _FOLDER_KEYS:
        return f"https://drive.google.com/drive/folders/{ident}"
    return f"https://drive.google.com/open?id={ident}"


def file_name(file_id: str) -> str:
    """A Drive file's name, from what Drive's own metadata called it, or ""
    when nothing has. Never raises."""
    if not file_id:
        return ""
    try:
        from openexecutive.memory import drive_reads

        return drive_reads.name_of(file_id)
    except Exception:
        return ""


def _moment(value: Any, zone: tzinfo) -> datetime | None:
    if not isinstance(value, str) or "T" not in value:
        return None
    try:
        dt = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    # A time with no offset is already the company's local time.
    return dt.astimezone(zone) if dt.tzinfo is not None else dt


def _clock(dt: datetime) -> str:
    return f"{dt.hour % 12 or 12}:{dt.minute:02d}"


def when(start: Any, end: Any = None, zone: tzinfo | None = None) -> str | None:
    """``Tue Nov 18, 11:00 to 11:30 AM`` in the company's time zone, or
    None when ``start`` isn't a date and time."""
    zone = zone or workspace_settings.get_user_timezone()
    first = _moment(start, zone)
    if first is None:
        return None
    day = f"{first:%a} {first:%b} {first.day}"
    last = _moment(end, zone)
    if last is None or last <= first:
        return f"{day}, {_clock(first)} {first:%p}"
    if last.date() != first.date():
        return f"{day}, {_clock(first)} {first:%p} to {last:%a} {last:%b} {last.day}, {_clock(last)} {last:%p}"
    if f"{first:%p}" == f"{last:%p}":
        return f"{day}, {_clock(first)} to {_clock(last)} {last:%p}"
    return f"{day}, {_clock(first)} {first:%p} to {_clock(last)} {last:%p}"


def _names(value: Any) -> str | None:
    """The People names for a list of person ids, or None."""
    ids = value if isinstance(value, list) else [value]
    try:
        from openexecutive.people import registry

        names = []
        for raw in ids:
            person = registry.get_person(int(raw), include_contacts=True)
            if person is None:
                return None
            names.append(person.full_name or person.email or "someone")
    except Exception:
        return None
    return ", ".join(names) if names else None


_STYLES = (("bold", "bold"), ("italic", "italic"), ("underline", "underlined"))


def doc_change(tool: str, tool_input: dict[str, Any]) -> str:
    """What a Doc edit does, in a line ("Replace characters 10 to 24 with
    the text below", "Make characters 1 to 12 bold"), or ""."""
    if not tool.endswith("modify_doc_text"):
        return ""
    start, end = tool_input.get("start_index"), tool_input.get("end_index")
    span = (
        f"characters {start} to {end}" if start is not None and end is not None
        else f"character {start}" if start is not None
        else f"up to character {end}" if end is not None else "the doc"
    )
    text = tool_input.get("text")
    if isinstance(text, str) and text:
        if end is not None:
            return f"Replace {span} with the text below"
        return f"Add the text below at {span}" if start is not None else "Add the text below"
    looks = [word for key, word in _STYLES if tool_input.get(key) is True]
    looks += [f"not {word}" for key, word in _STYLES if tool_input.get(key) is False]
    if tool_input.get("font_size"):
        looks.append(f"size {tool_input['font_size']}")
    if tool_input.get("font_family"):
        looks.append(f"in {tool_input['font_family']}")
    if not looks:
        return ""
    return f"Make {span} " + (", ".join(looks[:-1]) + " and " + looks[-1] if len(looks) > 1 else looks[0])


def plain(tool: str, tool_input: Any) -> list[dict[str, Any]]:
    """Each field of the call worth showing, as ``{"field", "value"}`` in
    plain words: never a file's bytes, an internal name or the plumbing."""
    if not isinstance(tool_input, dict):
        return []
    google = isinstance(tool, str) and tool.startswith("google_workspace__")
    # One of our own tools, not a connected app's ("server__tool").
    own = isinstance(tool, str) and "__" not in tool
    # A connected app's look-up: its paging and left-out addresses are
    # folded away. A step that acts shows every field as it will run.
    look = not own and isinstance(tool, str) and _only_looks(tool)
    out: list[dict[str, Any]] = []
    refs: list[dict[str, Any]] = []
    seen: set[str] = set()

    if own and tool in _OWN_LINES:
        lines = _OWN_LINES[tool](tool, tool_input)
        if lines:
            return lines

    def label(key: str) -> str:
        if own:
            known, word = own_field(tool, key)
            if known and word:
                return word
        mine = _GOOGLE_LABELS.get(key.strip().lower()) if google else None
        return mine or _label(key)

    start_key = next((k for k in _STARTS if k in tool_input), None)
    end_key = next((k for k in _ENDS if k in tool_input), None)
    shown_when = when(tool_input.get(start_key), tool_input.get(end_key)) if start_key else None
    for key, value in tool_input.items():
        key = str(key)
        norm = key.strip().lower()
        if shown_when is not None and norm in (start_key, end_key):
            if norm == start_key:
                out.append({"field": "When", "value": shown_when})
                seen.add("When")
            continue
        if own and tool.startswith("browser_") and norm == "doing":
            # What the step says it is for, in its own few words.
            from openexecutive.orchestrator.take_the_lead import _own_line

            said = _own_line(tool_input)
            if said:
                out.append({"field": _WHAT_FOR, "value": said})
                seen.add(_WHAT_FOR)
            continue
        if own and own_field(tool, key) == (True, None) and norm not in _LABELS:
            continue
        if own and norm == "url" and isinstance(value, str) and value.startswith(("http://", "https://")):
            # A page as a link, by its site and path: never a bare address.
            from openexecutive.orchestrator.take_the_lead import _page_words

            out.append({"field": label(key), "value": _page_words(value) or value, "href": value})
            seen.add(label(key))
            continue
        if own and norm == "run_at":
            # A follow-up's time as a person reads it, in the company's zone.
            from openexecutive.orchestrator.take_the_lead import _when_words

            at = _when_words(value)
            if at:
                if "When" not in seen:
                    out.append({"field": "When", "value": at})
                    seen.add("When")
                continue
        if norm in _PEOPLE_IDS and value not in (None, "", [], {}):
            names = _names(value)
            if names is not None:
                out.append({"field": "With", "value": names})
                seen.add("With")
                continue
        if own:
            # Our own tools name people, departments and goals by their
            # number: the card shows the name, and never a bare number.
            named = _own_ref(tool, norm, value)
            if named is not None:
                if named:
                    field = named[0] if named[0] not in seen else f"{named[0]} ({key.replace('_', ' ')})"
                    out.append({"field": field, "value": named[1]})
                    seen.add(field)
                elif value not in (None, "", 0, [], {}):
                    # Shown only when the call names nothing else.
                    refs.append({"field": label(key), "value": _text(value)})
                continue
        if norm in _REFS and value not in (None, "", [], {}):
            refs.append({"field": label(key), "value": _text(value)})
            continue
        if google and norm == "replace_text" and value == "":
            out.append({"field": label(key), "value": "(nothing: it deletes what it finds)"})
            continue
        if (google and norm in _GOOGLE_ACCOUNT) or norm in _HIDDEN or value is None or value == "" or value == [] or value == {}:
            continue
        if look and norm in _LOOK_PLUMBING:
            continue
        if look and norm in ("query", "q") and isinstance(value, str) and _LEFT_OUT.search(value):
            # The search itself, then how many addresses it skips.
            skipped = _LEFT_OUT.findall(value)
            emails = {e.lower() for group in skipped for e in _ADDRESS.findall(group)}
            count = len(emails) or len(skipped)
            kept = " ".join(_LEFT_OUT.sub("", value).split())
            noun = "address" if count == 1 else "addresses"
            out.append({"field": label(key), "value": f"{kept} (leaving out mail to or from {count} {noun})"})
            seen.add(label(key))
            continue
        if norm in _SHOWN_UNLESS_DEFAULT and str(value).strip().lower() in _SHOWN_UNLESS_DEFAULT[norm]:
            continue
        extra: dict[str, Any] = {}
        # A JSON string of rows only counts for a sheet's values: anywhere
        # else (a mail body) it is sent as written, so it shows as written.
        rows = _grid(value) if isinstance(value, list) or (google and norm == "values") else None
        if _is_bytes(key, value):
            kind = _kind(tool_input)
            field, text = "File", f"{kind + ' file' if kind else 'A file'}, {_size(value)}"
        elif google and (norm in _FOLDER_KEYS or norm in _FILE_KEYS) and _drive_link(norm, value):
            # The file by its name, linked; a bare link only says "open it".
            link = str(_drive_link(norm, value))
            ident = value[0] if isinstance(value, list) else value
            name = file_name(str(ident))
            field, text = label(key), name or _OPENS.get(norm, "Open the folder")
            extra = {"href": link}
        elif google and norm in _RANGE_KEYS and isinstance(value, str):
            field, text = label(key), cells(value)
        elif rows is not None:
            # A sheet's rows: a table on the page, every cell as a line where
            # a table can't be drawn.
            field, text = label(key), _rows_text(rows)
            # The first row is a header only when the rows start at row 1.
            area = next((tool_input[k] for k in _RANGE_KEYS if isinstance(tool_input.get(k), str)), "")
            start = _CELLS.fullmatch(str(area).rpartition("!")[2].strip())
            header = start is not None and start["r1"] == "1"
            extra = {"table": rows, "header": header}
        elif own and norm in _OWN_FORMATS.get(tool, {}):
            field, text = label(key), _OWN_FORMATS[tool][norm](value)
        else:
            # Words are shown whole: Approve does exactly what the card shows.
            field, text = label(key), _text(value)
        if field in seen:
            field = f"{field} ({key.replace('_', ' ')})"
        seen.add(field)
        out.append({"field": field, "value": text, **extra})
    change = doc_change(tool, tool_input) if google else ""
    if change:
        # The line says which characters: the bare positions go.
        out = [d for d in out if d["field"] not in ("From character", "To character")]
        out.insert(0, {"field": "Change", "value": change})
    if own and tool == "suggest_workflow":
        # Who the suggestion (with its link and inputs) goes to.
        to = _send_to(tool_input)
        if to:
            out.insert(0, {"field": "Send to", "value": to})
    # A call that names only what it acts on (send this draft, delete this
    # message) still shows that, never an empty card.
    return out or refs


def _own_ref(tool: str, norm: str, value: Any) -> tuple[str, str] | tuple[()] | None:
    """For one of our own tools' reference fields, the (label, name) the
    card shows: a person, a department or a goal by name. ``()`` when the
    field is a record's number only the system reads (a task's, a card's): it
    shows only on a card that names nothing else. None for any other field."""
    from openexecutive.orchestrator import take_the_lead

    target = take_the_lead._TARGET_KEYS.get(tool)
    if target is not None and target[1] != "person" and norm == target[0]:
        # A chat app's own id for who it goes to: their name when they're
        # on People, else the id, the only way to tell who it reaches.
        if value in (None, ""):
            return ()
        person = take_the_lead._target_person(tool, {target[0]: value})
        if person is None and target[1] == "text":
            # A text conversation's id means nothing to anyone: the card
            # names it from ``to_words`` (``served``).
            return ("To", "A conversation on their phone")
        return ("To", (person.full_name or person.email or str(value)) if person is not None else str(value))
    if norm.endswith("person_ids"):
        ids = value if isinstance(value, list) else [value]
        if not [i for i in ids if i not in (None, "")]:
            return ()
        # Each by name; one People doesn't have still counts, so the card
        # shows everyone Approve reaches.
        each = [_names(i) or ("someone not on People" if _record_number(i) else _text(i)) for i in ids]
        return ("With", ", ".join(each))
    if norm.endswith("person_id"):
        if value in (None, "", 0):
            return ()
        label = "To" if tool == "message_person" and norm == "person_id" else _PERSON_LABELS.get(norm, "Who")
        if tool == "assign_open_loop" and norm == "person_id":
            label = "Assigned to"
        names = _names(value)
        if names:
            return (label, names)
        # A number People doesn't have; anything else is shown as it is.
        return (label, "Someone not on People" if _record_number(value) else _text(value))
    if norm == "department_slug":
        return ("Department", _department(value)) if value else ()
    if norm in ("goal_id", "for_goal_id"):
        goal = _goal(value)
        return ("Goal", goal) if goal else ()
    if (norm.endswith("_id") or norm.endswith("_ids")) and _record_number(value):
        return ()
    return None


def _record_number(value: Any) -> bool:
    """Whether a value is one of our own records' numbers (a task's, a
    card's): never a yes/no or an account a step sets, which show."""
    values = value if isinstance(value, list) else [value]
    return bool(values) and all(isinstance(v, int) and not isinstance(v, bool) for v in values)


def department_name(slug: Any) -> str:
    """A department's name as the company calls it (``_department``)."""
    return _department(slug)


def _department(slug: Any) -> str:
    """A department's name, or its slug in words when it isn't found."""
    try:
        from openexecutive.departments.store import get_department

        dept = get_department(str(slug))
        if dept is not None and dept.config.title:
            return dept.config.title
    except Exception:
        pass
    return str(slug).replace("_", " ").replace("-", " ").strip().capitalize()


def _goal(goal_id: Any) -> str:
    """A goal's key result, or "" when there's none by that number."""
    try:
        from openexecutive.departments.store import get_goal

        goal = get_goal(int(goal_id)) if int(goal_id) else None
    except Exception:
        return ""
    return goal.key_result if goal is not None else ""


def held_steps(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Every call a held card runs on Approve: its ``steps`` when one card
    holds several (levels.hold_many), else its one ``input``."""
    steps = payload.get("steps")
    if isinstance(steps, list) and len(steps) > 1 and all(isinstance(s, dict) for s in steps):
        return steps
    tool_input = payload.get("input")
    return [tool_input] if isinstance(tool_input, dict) else []


def plain_steps(tool: str, steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """``plain`` for each call one card holds, numbered when there are
    several, so the card shows everything Approve does."""
    if len(steps) == 1:
        return plain(tool, steps[0])
    return [
        {**detail, "field": f"{n}. {detail['field']}"}
        for n, step in enumerate(steps, 1)
        for detail in plain(tool, step)
    ]


def _file_of(tool_input: dict[str, Any]) -> str:
    for key in ("spreadsheet_id", "document_id", "presentation_id", "file_id"):
        value = tool_input.get(key)
        if isinstance(value, str) and _DRIVE_ID.match(value):
            return value
    return ""


def _named(payload: dict[str, Any], tool_input: dict[str, Any]) -> dict[str, str]:
    """The card's title and summary with the file's name in place of "a
    spreadsheet" ("Update Launch tracker (Google Sheets)"), when the step
    names a Drive file only by its id and its name is known; {} otherwise.
    Only a title the card would have made from the call itself is
    rewritten."""
    tool = str(payload.get("tool") or "")
    if not payload.get("mcp") or not tool.startswith("google_workspace__") or payload.get("steps"):
        return {}
    from openexecutive.orchestrator import take_the_lead

    if take_the_lead._first_text(tool_input, take_the_lead._MCP_NAME_KEYS):
        return {}
    name = file_name(_file_of(tool_input))
    if not name:
        return {}
    named_input = {**tool_input, "title": name}
    out: dict[str, str] = {}
    for key in ("headline", "summary"):
        shown = payload.get(key)
        if not isinstance(shown, str) or not shown:
            continue
        for private in (True, False):
            try:
                if shown == take_the_lead.title(tool, tool_input, mcp=True, private=private):
                    out[key] = take_the_lead.title(tool, named_input, mcp=True, private=private)
                    break
                for quote in (True, False):
                    if shown == take_the_lead.summarize(tool, tool_input, mcp=True, quote=quote):
                        out[key] = take_the_lead.summarize(tool, named_input, mcp=True, quote=quote)
                        break
            except Exception:
                continue
            if key in out:
                break
    return out


def _why(payload: dict[str, Any], steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """For a step that waited because it's about money, the words that
    matched, so the card shows why ("…Growth $200 a month…")."""
    if payload.get("kind") != "money":
        return []
    from openexecutive.orchestrator import take_the_lead

    text = "\n".join(t for step in steps for t in take_the_lead._strings(step))
    quote = take_the_lead.money_quote(text)
    return [{"field": "The amount it saw", "value": f"“{quote}”"}] if quote else []


def _own_name(tool: str) -> tuple[str, ...]:
    """A tool's own name as words ("post journal entry"): the line a step
    gets when nothing names it plainly (``take_the_lead.summarize``)."""
    names = (str(tool or ""), str(tool or "").split("__", 1)[-1])
    return tuple(dict.fromkeys(" ".join(re.split(r"[_\-\s]+", n)).strip().lower() for n in names if n))


def yes_word(line: str, *, steps: int = 1, tool: str = "") -> str:
    """What the yes button says on the card of a step whose line is ``line``:
    the step's own verb ("Send" for "Email Leo Park", "Call", "Open it",
    "Book it"), else "Do it". A card of several steps says how many ("Send all 3").
    A line that is only ``tool``'s own name (a connected app's
    "Post journal entry", "Open position") says "Do it": its first word is
    the app's, not a verb this knows, unless the name itself says send."""
    text = " ".join((line or "").split())
    first = text.split(None, 1)[0].rstrip(":") if text else ""
    word = next((yes for order, yes in _YES_BY_ORDER if first == order), YES)
    low = text.lower()
    if first not in _PLAIN_SENDS and any(
        low == name or low.startswith((name + " ", name + ":")) for name in _own_name(tool)
    ):
        word = YES
    if steps > 1:
        return f"{'Do' if word == 'Open it' else word.removesuffix(' it')} all {steps}"
    return word


# A choice longer than this reads as a paragraph, not a button: the card's
# own verb says it instead.
CHOICE_MAX = 60


def choice_lines(title: str, yes: str) -> tuple[str, str]:
    """The card's two plain choices as sentences: what pressing yes does
    (its title: "Email Leo Park", "Post to the Marketing room on Slack")
    and what not doing it means ("Don't email Leo Park"). A title too long
    for a button, or none, keeps the verb (``yes``) and "Skip"."""
    line = " ".join((title or "").split()).rstrip(".")
    # A quoted message is never part of the choice: "Text Leo: “ok”" says
    # "Text Leo", however short.
    line = line.split(": \u201c", 1)[0]
    if ": " in line and len(line) > CHOICE_MAX:
        # "Follow up Dec 14, 9:00 AM: Pay the bill": the step, not its subject.
        line = line.split(": ", 1)[0]
    low = line.lower()
    if not line or len(line) > CHOICE_MAX or low.startswith(("waiting on you", "don't ")) or re.match(r"(yes|ok|okay)\b", low):
        return yes, NO
    # "Email Dana" -> "Don't email Dana"; an acronym keeps its case ("RSVP").
    first = line[:1].lower() if line[1:2].islower() else line[:1]
    return line, f"Don't {first}{line[1:]}"


def yes_for(count: int) -> str:
    """The yes button of a card that does ``count`` things at once (a card of
    actions): "Do it", "Do all 3"."""
    return YES if count <= 1 else f"Do all {count}"


def served(payload: dict[str, Any], *, reader_id: int | None = None, waiting: bool = True) -> dict[str, Any]:
    """A held step's payload as a page reads it: its details in plain words
    (cards held before this read raw), its title naming the file it works
    on, and no field long enough to be a file's bytes. Approve never reads
    this copy. What the other side wrote on a text reply is the phone
    owner's private messages: the card keeps only which texts (``replying_to``),
    and their words are read here, as kept now, only for that person
    (``reader_id`` equal to ``acting_for``); no one when the reader isn't
    known, and nothing once the texts are no longer kept. The same goes for
    what came in after it was held (``seen_upto``): shown as Since then, so
    a tap never sends a reply the conversation has moved past unseen, and
    only while it still ``waiting``: once answered, what came after is
    history, not news it was decided on."""
    tool_input = payload.get("input")
    if not isinstance(tool_input, dict):
        return payload
    out = dict(payload)
    they_wrote = since = ""
    if reader_id is not None and reader_id == payload.get("acting_for"):
        with contextlib.suppress(Exception):
            from openexecutive.orchestrator.text_tools import since_seen
            from openexecutive.orchestrator.text_tools import they_wrote as words_of

            if payload.get("replying_to"):
                they_wrote = words_of(reader_id, payload.get("replying_to"))
            if waiting and payload.get("seen_upto") is not None:
                since = since_seen(reader_id, tool_input.get("conversation_id"), payload.get("seen_upto"))
    steps = held_steps(payload)
    out["details"] = plain_steps(str(payload.get("tool") or ""), steps) + _why(payload, steps)
    to_words = payload.get("to_words")
    reach = {(str(s.get("conversation_id") or ""), str(s.get("to") or "")) for s in steps}
    if isinstance(to_words, str) and to_words.strip() and len(reach) == 1:
        # Who it reaches, named on the turn that held it (a text): named
        # for the first step, so only where every step reaches the same one.
        out["details"] = [
            {**d, "value": to_words.strip()}
            if isinstance(d, dict) and re.fullmatch(r"(\d+\. )?To", str(d.get("field") or "")) else d
            for d in out["details"]
        ]
    if since.strip():
        # What came after it was held, right above the reply.
        out["details"] = [{"field": SINCE_THEN, "value": since.strip(), "quote": True}, *out["details"]]
    if they_wrote.strip():
        # A reply shows what it answers first, then the reply.
        out["details"] = [{"field": THEY_WROTE, "value": they_wrote.strip(), "quote": True}, *out["details"]]
    with contextlib.suppress(Exception):
        out.update(_named(payload, tool_input))
    # What its yes button says, from the step's own line.
    out["yes"] = yes_word(
        str(payload.get("headline") or payload.get("summary") or ""), steps=len(steps), tool=str(payload.get("tool") or ""),
    )
    # Its choices spelled out: what yes does, and what no means.
    out["yes_line"], out["no_line"] = choice_lines(str(out.get("headline") or out.get("summary") or ""), out["yes"])

    def short(step: dict[str, Any]) -> dict[str, Any]:
        return {k: ("" if isinstance(v, str) and len(v) > SERVED_MAX else v) for k, v in step.items()}

    out["input"] = short(tool_input)
    if isinstance(payload.get("steps"), list):
        out["steps"] = [short(s) if isinstance(s, dict) else s for s in payload["steps"]]
    return out


def _first_name(full: str) -> str:
    return (full or "").strip().split(" ")[0] if (full or "").strip() else ""


def _readers_title(
    payload: dict[str, Any], *, asker_id: object, approver_id: int | None, viewer_id: int | None,
) -> str:
    """A held step's title for the person who asked for it or whose OK it
    waits for: who it goes to ("Email Dana Price"), where the card filed for
    everyone says only what it does ("Send an email"). They read the whole
    step under it anyway. "" for any other reader, and for a card that
    keeps its own title."""
    if viewer_id is None or viewer_id not in (asker_id, approver_id):
        return ""
    tool, tool_input = payload.get("tool"), payload.get("input")
    if not isinstance(tool, str) or not tool or not isinstance(tool_input, dict):
        return ""
    from openexecutive.orchestrator import take_the_lead

    mcp = bool(payload.get("mcp"))
    if mcp and take_the_lead._file_tool(tool):
        # A file's step is already named for its file (``served``).
        return ""
    # Only the title the card made from the call itself is reworded, never
    # one something else gave it, and a card with no title keeps its line.
    kept = payload.get("headline")
    filed = take_the_lead.title(tool, tool_input, mcp=mcp, private=False)
    if not isinstance(kept, str) or not kept.strip().lower().startswith(filed.lower()):
        return ""
    title = take_the_lead.title(tool, tool_input, mcp=mcp, private=True)
    title = title[:1].upper() + title[1:]
    more = len(held_steps(payload)) - 1
    return f"{title} and {more} more like it" if more > 0 else title


def top(payload: dict[str, Any], *, approver_id: int | None, viewer_id: int | None) -> dict[str, str]:
    """The lines every held step's card opens with, the same on every app
    (web, phone, chat apps):

    - ``waiting_on``: whose OK it waits for, when that isn't the reader
      ("Alex"); empty when it's theirs or the reader isn't known ("Needs
      your OK").
    - ``started``: who started it: "You asked", "Alex asked", or "I started
      this" when no one on the team asked (Take the lead's own work).
    - ``waits``: why it waits, in a sentence.
    - ``title``: the card's title, naming the file it works on (``served``).
    - ``because``: why it waits in a few words ("it's about money"), for a
      one-line row (Home's Waiting on list); may be empty.
    - ``stack`` and ``says``: the stack it sits in on Home's For you and the
      words it would send, for that stack's one-line row (``stack_of``);
      ``quick`` ("yes" or "") says the row shows all of it, so its Do it
      may sit on the row (``quick_on_row``).
    """
    from openexecutive.people.store import get_person

    def name(person_id: object) -> str:
        if not isinstance(person_id, int):
            return ""
        with contextlib.suppress(Exception):
            person = get_person(person_id)
            if person is not None:
                return _first_name(person.full_name)
        return ""

    asker_id = payload.get("requested_by_person_id") or payload.get("asked_by_person_id")
    if isinstance(asker_id, int) and asker_id == viewer_id:
        started = "You asked"
    elif isinstance(asker_id, int) or payload.get("requested_by"):
        who = name(asker_id) or _first_name(str(payload.get("requested_by") or ""))
        started = f"{who} asked" if who else "Someone on the team asked"
    elif payload.get("source") == "chat":
        # Asked in a conversation by someone it can't name.
        started = "Someone asked"
    else:
        started = "I started this"
    # Unknown reader (a build with no one signed in): say it plainly, as
    # before, rather than name someone who may be the reader.
    waiting_on = name(approver_id) if None not in (approver_id, viewer_id) and approver_id != viewer_id else ""
    reason = " ".join(str(payload.get("reason") or "").split()).removesuffix(".")
    # A few words for a row's pill: the reason as held ("it's about money",
    # "your rule about Dana says to wait"), shortened only where it is long.
    from openexecutive.orchestrator.take_the_lead import CAREFUL_UNATTENDED

    because = (
        "it's a new kind of step" if payload.get("kind") == "training"
        else "Approvals is on Careful" if reason == CAREFUL_UNATTENDED else reason
    )
    if payload.get("kind") == "training":
        waits = "It's a new kind of step for me, so it waits for an OK once."
    elif reason:
        waits = f"It waits because {reason}."
    else:
        waits = "It waits for an OK."
    if waiting_on:
        waits += f" It's on {waiting_on}'s list."
    title = ""
    with contextlib.suppress(Exception):
        title = _readers_title(
            payload, asker_id=asker_id, approver_id=approver_id, viewer_id=viewer_id,
        ) or str(served(payload).get("headline") or "")
    stack, says = stack_of(payload)
    # The yes button's words, the same on a row as on the open card.
    yes = yes_word(
        str(payload.get("headline") or payload.get("summary") or ""), steps=len(held_steps(payload)) or 1,
        tool=str(payload.get("tool") or ""),
    )
    # The card's choices spelled out: what yes does, and what no means.
    yes_line, no_line = choice_lines(title, yes)
    return {
        "waiting_on": waiting_on, "started": started, "waits": waits, "title": title, "because": because,
        "stack": stack, "says": says, "quick": "yes" if quick_on_row(payload, stack, says, title) else "",
        "yes": yes, "yes_line": yes_line, "no_line": no_line,
    }


# Held steps Home's For you stacks together, by the tool they run (the name
# after a connected app's "__"): a text from the person's phone, an email.
_STACKS: dict[str, str] = {
    "send_text": "text",
    "send_gmail_message": "email",
    "send_mail": "email",
}
# Where the words a stacked step sends are kept: a text's `text`, Gmail's
# `body`, Outlook's `body.message.body.content` (Graph's sendMail).
_SAYS_KEYS = ("text", "body", "message", "content")


def _words_and_html(value: Any, depth: int = 0) -> tuple[str, bool]:
    """The words a step sends, and whether they're HTML: Gmail says so with
    the step's `body_format`, Outlook with `contentType` beside `content`."""
    if isinstance(value, str):
        return value, False
    if isinstance(value, dict) and depth < 4:
        for key in _SAYS_KEYS:
            found, html = _words_and_html(value.get(key), depth + 1)
            if found.strip():
                fmt = value.get("body_format") or value.get("contentType")
                return found, html or str(fmt or "").lower() == "html"
    return "", False


def _words_in(value: Any, depth: int = 0) -> str:
    return _words_and_html(value, depth)[0]


SAYS_MAX = 160


def quick_on_row(payload: dict[str, Any], stack: str, says: str, title: str) -> bool:
    """Whether a stacked step's row may carry its card's Do it: only a text
    whose row shows all of it (who it's to in the title, every word in
    ``says``), whose card would offer nothing after Do it (a "next time"
    rule) and on which nothing was said (Approve would send that). An email's subject and copies aren't on the row, so it opens its
    card. Never raises."""
    try:
        # Once something was said on the card (``said_input``), Approve sends
        # that, which the row doesn't show.
        if stack != "text" or not title or not says or payload.get("offers") or payload.get("said_input"):
            return False
        # Who it's to, as named when it was held, must be in the row's title
        # ("Text Dana"), not a bare "Send a text".
        to_words = payload.get("to_words")
        if not isinstance(to_words, str) or not to_words.strip() or to_words.strip() not in title:
            return False
        steps = held_steps(payload)
        return len(steps) == 1 and " ".join(_words_in(steps[0]).split()) == says
    except Exception:
        return False


def stack_of(payload: dict[str, Any]) -> tuple[str, str]:
    """Which stack a held step sits in on Home's For you ("text", "email",
    or "" for none), and the words it would send in one line, cut to
    ``SAYS_MAX``, for that stack's row. A card that holds several steps is
    in no stack. Never raises."""
    try:
        # Outlook's tools are hyphenated ("microsoft_365__send-mail").
        tool = str(payload.get("tool") or "").rsplit("__", 1)[-1].replace("-", "_")
        stack = _STACKS.get(tool, "")
        steps = held_steps(payload)
        if not stack or len(steps) != 1:
            return "", ""
        # What was said on the card is what Approve sends.
        said = payload.get("said_input")
        step = {**steps[0], **said} if isinstance(said, dict) else steps[0]
        words, html = _words_and_html(step)
        if html:
            from openexecutive.integrations.workspace._html import html_to_text

            words = html_to_text(words)
        line = " ".join(words.split())
        if len(line) > SAYS_MAX:
            line = line[: SAYS_MAX - 1].rstrip() + "…"
        return stack, line
    except Exception:
        return "", ""


# A field ``step_words`` keeps: one short value.
_STEP_VALUE_MAX = 90
# The fields that say what a step is (by their plain label): who, where,
# when, which thing. Anything else (a call's brief, a message, notes) is the
# step's working, left out however short.
_STEP_FIELDS = frozenset({
    "Who", "To", "Cc", "Bcc", "Guests", "With", "Subject", "Title", "Name", "File name", "File",
    "Doc", "Sheet", "Slides", "Folder", "When", "At", "Start", "End", "Where", "Owner",
    "Assigned to", "For",
})
_STEP_WORDS_MAX = 240


def step_words(payload: dict[str, Any], zone: tzinfo | None = None) -> str:
    """What a held step does, in one line of its short fields
    ("Who: Logan Brooks; To: (605) 555-0147; At: Thu Dec 3, 10:30 AM"), so
    a summary of the card can say what the decision is. A date and time
    reads in the company's time zone; only the fields that say what it is
    (``_STEP_FIELDS``) are kept, and none long or many-line. "" when nothing short is there."""
    tool, tool_input = payload.get("tool"), payload.get("input")
    if not isinstance(tool, str) or not isinstance(tool_input, dict):
        return ""
    zone = zone or workspace_settings.get_user_timezone()
    parts: list[str] = []
    for row in plain(tool, tool_input):
        value = row.get("value")
        if not isinstance(value, str) or row.get("field") not in _STEP_FIELDS:
            continue
        shown = when(value, zone=zone) or " ".join(value.split())
        if not shown or "\n" in value.strip() or len(shown) > _STEP_VALUE_MAX:
            continue
        parts.append(f"{row.get('field')}: {shown}")
    line = "; ".join(parts)
    return line if len(line) <= _STEP_WORDS_MAX else line[: _STEP_WORDS_MAX - 1].rstrip() + "…"


def step_payload(decision_id: int, *, viewer_id: int | None, principal: bool) -> dict[str, Any] | None:
    """A held step's stored payload by its decision, for a reader who may
    open that decision as ``GET /decisions/{id}`` would let them
    (``api.routes.decisions.shown_to``). None for anyone else, or when it
    can't be read."""
    from openexecutive.api.routes.decisions import shown_to
    from openexecutive.memory.decision_ledger import get_decision_instance

    try:
        instance = get_decision_instance(decision_id)
        if instance is None or not shown_to(instance, viewer_id, principal=principal):
            return None
        payload = json.loads(instance.proposed_payload_json or "")
    except Exception:
        return None
    return payload if isinstance(payload, dict) else None


def held_top(decision_id: int, viewer_id: int | None) -> dict[str, str] | None:
    """``top`` for a held step's card by its decision, or None when it
    can't be read."""
    from openexecutive.memory.decision_ledger import get_decision_instance

    try:
        instance = get_decision_instance(decision_id)
        payload = json.loads(instance.proposed_payload_json or "") if instance is not None else None
    except Exception:
        return None
    if not isinstance(payload, dict) or instance is None:
        return None
    return top(payload, approver_id=instance.approver_person_id, viewer_id=viewer_id)
