#!/usr/bin/env python3
"""Connect YOUR OWN Gmail for Act as me (one-time, per person).

Act as me lets the Executive write drafts as you, in your own Gmail — never
from its own account, and never through the MCP gateway the model can reach.
This mints the credential it uses: a browser sign-in as you, asking only for
Gmail read + compose (drafts), and writes one file named from a hash of your
address. With --calendar it also asks for your calendar's events
(calendar.events), for Read my calendar under Act as me: it reads your
calendar, and answers a meeting invite as you when you tap Accept or Decline
on its card (or accepts one on its own under Handle it for me). Run it again
with --calendar to add that to a sign-in you made without it, or made with
read-only calendar access before invites could be answered.

Run it where you can open a browser, with the Executive's Google OAuth client
exported (the same Desktop client scripts/mint-google-token.py uses):

    export GOOGLE_OAUTH_CLIENT_ID=...apps.googleusercontent.com
    export GOOGLE_OAUTH_CLIENT_SECRET=...
    uv run --with google-auth-oauthlib python scripts/connect-own-gmail.py --email you@example.com

The file lands in $DELEGATION_GOOGLE_CREDENTIALS_DIR (default:
./delegation-credentials). Copy it onto the API's volume, into the directory
the API's DELEGATION_GOOGLE_CREDENTIALS_DIR points at (Docker:
/data/delegation_google/). No restart is needed — it is read on each use.
--email is the address on your People entry. Sign in to any mailbox of
yours: signing in shows it's yours, and the file saves the mailbox you
signed in to, which is checked on each use. Run it again to replace that
mailbox, or with --add to connect another mailbox of yours beside it (work,
personal, ...): it lands in a folder named like your file, with ``.d`` on the
end — copy the folder too. Do NOT commit the file — it holds your refresh
token.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import sys
import urllib.request
from typing import Any

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
]
CALENDAR_SCOPE = "https://www.googleapis.com/auth/calendar.events"
TOKEN_URI = "https://oauth2.googleapis.com/token"
PROFILE_URL = "https://gmail.googleapis.com/gmail/v1/users/me/profile"
CREDENTIAL_VERSION = 1


def email_key(email: str) -> str:
    """The file stem for ``email`` — must match delegation.gmail.email_key."""
    return hashlib.sha256(email.strip().lower().encode()).hexdigest()[:16]


def mailbox_field(email: str, mailbox: str | None) -> dict[str, str]:
    """The file's ``mailbox`` entry: the mailbox signed in to, when it isn't
    ``email`` — must match delegation.gmail.mailbox_field."""
    address = (mailbox or "").strip().lower()
    return {"mailbox": address} if address and address != email.strip().lower() else {}


def credential_payload(
    email: str, refresh_token: str, client_id: str, client_secret: str, *, scopes: list[str] | None = None,
    mailbox: str | None = None,
) -> dict[str, Any]:
    """The file's content — the format delegation.gmail.load_credential reads."""
    return {
        "version": CREDENTIAL_VERSION,
        "email": email.strip().lower(),
        **mailbox_field(email, mailbox),
        "scopes": scopes or SCOPES,
        "authorized_user": {
            "refresh_token": refresh_token,
            "client_id": client_id,
            "client_secret": client_secret,
            "token_uri": TOKEN_URI,
        },
    }


def credential_file(directory: pathlib.Path, email: str, *, added: str | None = None) -> pathlib.Path:
    """Where the file goes — must match delegation.gmail.credential_path: your
    first mailbox under your own address, an ``added`` one (--add) in your
    own folder beside it, named from its address."""
    address = (added or "").strip().lower()
    if address and address != email.strip().lower():
        return directory / f"{email_key(email)}.d" / f"{email_key(address)}.json"
    return directory / f"{email_key(email)}.json"


def first_mailbox(directory: pathlib.Path, email: str) -> str:
    """The address your first mailbox's file opens (its ``mailbox``, else
    ``email``), or "" with no first file — must match delegation.gmail.mailbox_of."""
    path = directory / f"{email_key(email)}.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    mailbox = str(data.get("mailbox") or "").strip().lower() if isinstance(data, dict) else ""
    return mailbox or email.strip().lower()


def add_conflict(directory: pathlib.Path, email: str, opened: str) -> str:
    """Why ``opened`` can't be added beside your first mailbox, or "". Your
    own address is always your first mailbox's place, and a mailbox already
    there isn't added twice."""
    address, own = opened.strip().lower(), email.strip().lower()
    if address == own:
        return (f"{address} is your own address, which is your first mailbox's place: "
                "run it again without --add to connect it there.")
    if address == first_mailbox(directory, email):
        return f"{address} is already your first mailbox."
    return ""


def write_credential(
    directory: pathlib.Path, email: str, payload: dict[str, Any], *, added: str | None = None,
) -> pathlib.Path:
    """Write the file with owner-only permissions (0700 directories, 0600 file)."""
    directory.mkdir(parents=True, exist_ok=True)
    os.chmod(directory, 0o700)
    path = credential_file(directory, email, added=added)
    path.parent.mkdir(exist_ok=True)
    os.chmod(path.parent, 0o700)
    tmp = path.with_suffix(".json.tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    os.replace(tmp, path)
    os.chmod(path, 0o600)
    return path


def _need(key: str) -> str:
    value = os.environ.get(key, "").strip()
    if not value:
        sys.exit(f"error: {key} must be exported in this shell first")
    return value


def _profile_email(access_token: str) -> str:
    request = urllib.request.Request(PROFILE_URL, headers={"Authorization": f"Bearer {access_token}"})
    with urllib.request.urlopen(request, timeout=15) as resp:  # noqa: S310 — fixed https URL
        return str(json.load(resp).get("emailAddress") or "").strip().lower()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--email", required=True, help="Your own Gmail address (as on your People entry)")
    parser.add_argument("--calendar", action="store_true", help="Also allow your calendar: read it, and answer invites you accept or decline (Read my calendar)")
    parser.add_argument("--add", action="store_true", help="Add this mailbox to the ones you already connected, instead of replacing your first one")
    args = parser.parse_args()
    scopes = [*SCOPES, CALENDAR_SCOPE] if args.calendar else SCOPES
    email = args.email.strip().lower()
    if "@" not in email:
        sys.exit("error: --email must be an email address")

    client_id = _need("GOOGLE_OAUTH_CLIENT_ID")
    client_secret = _need("GOOGLE_OAUTH_CLIENT_SECRET")
    from google_auth_oauthlib.flow import InstalledAppFlow

    flow = InstalledAppFlow.from_client_config(
        {
            "installed": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": TOKEN_URI,
                "redirect_uris": ["http://localhost"],
            }
        },
        scopes=scopes,
    )
    calendar = " and access to your calendar's events (read, and answer invites)" if args.calendar else ""
    print(f"Opening a browser: sign in as {email} and allow read + draft access to Gmail{calendar}.")
    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline", login_hint=email)
    if not creds.refresh_token:
        sys.exit("error: Google returned no refresh token — run it again (it asks for consent each time).")
    opened = _profile_email(creds.token)
    if "@" not in opened:
        sys.exit("error: couldn't read the address of the mailbox you signed in to — run it again.")
    if opened != email:
        print(f"Saving {opened} as the mailbox for {email}.")

    directory = pathlib.Path(
        os.environ.get("DELEGATION_GOOGLE_CREDENTIALS_DIR") or pathlib.Path.cwd() / "delegation-credentials"
    )
    if args.add and (conflict := add_conflict(directory, email, opened)):
        sys.exit(f"error: {conflict}")
    path = write_credential(
        directory, email, credential_payload(email, creds.refresh_token, client_id, client_secret, scopes=scopes, mailbox=opened),
        added=opened if args.add else None,
    )
    print(f"Saved {path}")
    print("Copy it into the API's DELEGATION_GOOGLE_CREDENTIALS_DIR (Docker: /data/delegation_google/),")
    print("then open Handled → Your email. Do not commit it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
