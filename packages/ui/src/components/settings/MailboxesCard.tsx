"use client";

import { useEffect, useState } from "react";

import SettingsCard from "@/components/settings/SettingsCard";
import Switch from "@/components/Switch";
import Button from "@/components/ui/Button";
import {
  getMailboxes,
  removeMailbox,
  updateMailbox,
  type OwnMailbox,
  type OwnMailboxes,
} from "@/lib/api";

// Handled › Your email: every mailbox of yours it works in. Your first one
// (the one How far it goes as you names, whose Check for replies is Draft
// replies to your inbox there), then each one you added, each with its own
// name and its own Check for replies. A brand-new email starts from the
// default one. Backed by /delegation/mailboxes. Shown once you have a
// mailbox connected; nothing here changes what waits for you or goes on its
// own: Approvals decides that, the same for every mailbox.

const NAME_MAX = 40;

function providerLabel(provider: string): string {
  return provider === "microsoft" ? "Outlook" : "Gmail";
}

export default function MailboxesCard() {
  const [list, setList] = useState<OwnMailboxes | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    getMailboxes(controller.signal)
      .then(setList)
      .catch(() => { /* the card stays away: nothing to show */ });
    return () => controller.abort();
  }, []);

  if (!list || list.mailboxes.length === 0) return null;
  const several = list.mailboxes.length > 1;

  // True when the change was saved, so a form can stay open on a failure.
  const run = async (id: string, change: () => Promise<OwnMailboxes>): Promise<boolean> => {
    setBusy(id);
    setError(null);
    try {
      setList(await change());
      return true;
    } catch (exc) {
      setError(exc instanceof Error ? exc.message : "Couldn't change that mailbox.");
      return false;
    } finally {
      setBusy(null);
    }
  };

  return (
    <SettingsCard
      title="Your mailboxes"
      description={
        several
          ? "It reads and writes in each of these. A reply goes from the mailbox the email came to; a new email starts from your default."
          : "Add another mailbox of yours, like a personal or a board address, and it works in that one too."
      }
    >
      <ul className="space-y-3">
        {list.mailboxes.map((box) => (
          <MailboxRow
            key={box.id}
            box={box}
            several={several}
            busy={busy === box.id}
            onChange={(update) => run(box.id, () => updateMailbox(box.id, update))}
            onRemove={() => run(box.id, () => removeMailbox(box.id))}
          />
        ))}
      </ul>
      {error && (
        <p role="alert" className="mt-3 text-sm text-rose-500">
          {error}
        </p>
      )}
      <details className="group mt-4">
        <summary className="cursor-pointer text-sm font-medium text-accent hover:underline">Add a mailbox</summary>
        <p className="mt-2 text-sm text-fg-muted leading-relaxed">
          On a computer with a browser, run this and sign in to the mailbox you want to add, then put the file it
          writes where the API reads it:
        </p>
        <pre className="mt-2 whitespace-pre-wrap break-all rounded-xl border border-line bg-surface px-3 py-2 text-xs text-fg font-mono">
          {list.add_command}
        </pre>
        <p className="mt-3 text-sm text-fg-muted leading-relaxed">For an Outlook mailbox, run this instead:</p>
        <pre className="mt-2 whitespace-pre-wrap break-all rounded-xl border border-line bg-surface px-3 py-2 text-xs text-fg font-mono">
          {list.outlook_add_command}
        </pre>
      </details>
    </SettingsCard>
  );
}

function MailboxRow({
  box,
  several,
  busy,
  onChange,
  onRemove,
}: {
  box: OwnMailbox;
  several: boolean;
  busy: boolean;
  onChange: (update: { name?: string; default?: true; checking?: boolean }) => Promise<boolean>;
  onRemove: () => Promise<boolean>;
}) {
  const [naming, setNaming] = useState(false);
  const [name, setName] = useState(box.name);
  const [removing, setRemoving] = useState(false);
  const labelId = `mailbox-${box.id}`;
  const switchId = `mailbox-check-${box.id}`;

  return (
    <li className="rounded-xl border border-line px-4 py-3">
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <p id={labelId} className="text-[15px] font-semibold text-fg break-words">
            {box.name || box.address}
            {several && box.default && (
              <span className="ml-2 rounded-full bg-surface-overlay px-2 py-0.5 text-xs font-medium text-fg-muted">
                Default
              </span>
            )}
          </p>
          <p className="text-sm text-fg-muted break-words">
            {box.name ? `${box.address} · ` : ""}
            {providerLabel(box.provider)}
          </p>
        </div>
        {!box.first && (
          <div className="flex flex-none items-center gap-2">
            <span id={switchId} className="text-sm text-fg-muted">
              Check for replies
            </span>
            <Switch
              checked={Boolean(box.checking)}
              disabled={busy}
              labelledBy={`${switchId} ${labelId}`}
              onChange={(checking) => void onChange({ checking })}
            />
          </div>
        )}
      </div>
      {box.first ? (
        <p className="mt-1 text-sm text-fg-muted">Its replies are Draft replies to your inbox, above.</p>
      ) : (
        box.checking && box.status_message && <p className="mt-1 text-sm text-fg-muted">{box.status_message}</p>
      )}
      {naming ? (
        <form
          className="mt-3 flex flex-wrap items-center gap-2"
          onSubmit={(event) => {
            event.preventDefault();
            void onChange({ name: name.trim() }).then((saved) => {
              if (saved) setNaming(false);
            });
          }}
        >
          <input
            aria-label="Name for this mailbox"
            className="h-9 min-w-0 flex-1 rounded-xl border border-line bg-surface px-3 text-sm text-fg"
            maxLength={NAME_MAX}
            placeholder="Work, Personal, Lakeside board"
            value={name}
            onChange={(event) => setName(event.target.value)}
          />
          <Button type="submit" size="sm" variant="primary" disabled={busy}>
            Save
          </Button>
          <Button type="button" size="sm" variant="ghost" onClick={() => setNaming(false)}>
            Cancel
          </Button>
        </form>
      ) : (
        <div className="mt-2 flex flex-wrap gap-2">
          <Button size="sm" variant="ghost" disabled={busy} onClick={() => setNaming(true)}>
            {box.name ? "Rename" : "Name it"}
          </Button>
          {several && !box.default && (
            <Button size="sm" variant="ghost" disabled={busy} onClick={() => void onChange({ default: true })}>
              Start new emails here
            </Button>
          )}
          {!box.first &&
            (removing ? (
              <>
                <Button size="sm" variant="danger" disabled={busy} onClick={() => void onRemove()}>
                  Remove it
                </Button>
                <Button size="sm" variant="ghost" onClick={() => setRemoving(false)}>
                  Keep it
                </Button>
              </>
            ) : (
              <Button size="sm" variant="ghost" disabled={busy} onClick={() => setRemoving(true)}>
                Remove
              </Button>
            ))}
        </div>
      )}
    </li>
  );
}
