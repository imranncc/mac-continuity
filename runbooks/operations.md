# Operations

## Before sharing

Keep each config, export, local bookmark folder and terminal log outside every sync root. Choose one dedicated trusted folder for exchange and one writer per alias. Review all relative paths. A project label may itself be sensitive. Confirm the receiver has the intended folder before using a bookmark.

## If a handoff stalls

| Symptom | Check | Stop or recover |
|---|---|---|
| Missing | Check the exact peer alias and that the provider has downloaded the file. | Verify with a fictional marker. Never infer that work disappeared. |
| Waiting | Compare local base labels and the relative directory, including case and links. | Restore the correct local root. Avoid creating an empty directory to hide a missing project. |
| Stale or future | Compare clocks and the receiver lifetime. | Correct clock errors. Recheck the underlying work before approving a fresh snapshot. |
| Refused write | Inspect the switch, peer alias, selection, available roots and destination. | Rebuild the preview. Never reuse approval after a visible difference. |
| Invalid or conflicting file | Pause writers. Compare checksums and inspect conflict copies privately. | Keep the last known good copy private. Reissue from one trusted writer. Never merge messages blindly. |
| Bookmark conflict | List local bookmarks privately and confirm existing ownership. | Use saved and checkpoint, review the revision, then forget only the obsolete entry. Confirm the local mapping before registration. |

Rollback consists of disabling publication and restoring a verified prior snapshot with its original timestamp if still relevant. Deleting a shared file cannot recall copies. If access fails, inspect file-provider permissions before changing the configuration. Stop when the destination or permission is uncertain.

## Foreground work

```sh
python3 -B -m continuity cedar.json run python3 -V
python3 -B -m continuity cedar.json run --mac-checks python3 -V
```

The config argument is positional. The run command uses only the local account, even when the hub is unavailable. It executes the supplied program directly and preserves its exit status. Never derive a command from a received message. A cooperating command inherits the lock descriptor. Use foreground programs that keep inherited descriptors open. A program that closes descriptors may release early and a child that inherits one may extend the lock. The lock coordinates neither other accounts nor other tools.

The optional macOS checks require working system probes and Xcode simulator tools. They defer on elevated memory pressure, a running build or a device outside Shutdown. Use `--reuse ID` only for your sole idle simulator after verifying ownership. No device is started or stopped. Check CPU before and during work separately. On contention defer. Never delete the lock file or loop until it opens.

## Two-device acceptance

Use clean test accounts, fictional names and an empty private exchange. Check each direction with a different note. Record only elapsed seconds, states, matching checksum yes/no, peer role and observed failures. Confirm the file arrives, the receiver resolves its own distinct parent, and the saved reference points there. Remove network access on one test peer, change the note on the other and let the receiver lifetime expire. Verify stale suppression, then reconnect and check the new note and checksum. Confirm an unavailable directory waits. Finish by disabling both writers and removing only the test data. A local rehearsal gives no evidence about provider delivery.

## Check delivery without displaying content

Run `python3 -B -m continuity birch.json status cedar oak` with the peer aliases you expect. Inspect each state, even if the command succeeds. Invalid means a file failed validation. Unavailable means the operating system could not read it. Check local permission and hydration first. Missing aliases stay separate. A current result reports counts and checksum. Treat even a status report as private.

### Work while the provider is offline

The bookmarks command reads only the current account's private path list. It accepts the same config argument for consistency but does not load it. A bookmark means that a path was registered at some point. Confirm the directory is still correct. No previous message text is cached locally by this command.

### Record a catalog acceptance check

On the sender create two fictional projects under one shared base, each with a different subdirectory. On the receiver provision only the first. Check the first receipt through an independent channel, then run reconcile using that checksum. The expected answer is one added and one waiting. Provision the second folder and repeat. Expect one unchanged and one added. With the same receipt once more, both should be unchanged. A deliberately wrong checksum must fail without changing the bookmarks.

To check a replacement, select a different fictional note, review the preview and supply the prior checksum on publication. Keep the receiving device offline until after the replacement. Check for the earlier receipt while offline and the new receipt after reconnection. Never treat unchanged availability or apparent freshness as proof of delivery.

| Direction | Elapsed seconds | Old receipt rejected | Waiting then added | Repeated call unchanged | New receipt matched | Remaining limitation |
|---|---:|---|---|---|---|---|
| Writer to reader | | | | | | |
| Reader to writer | | | | | | |

Leave unknown results blank. Do not record paths, receipts, account names or file contents in a public report.

## Diagnostics

The local report command prints the [mixed-state example](../examples/diagnosis.txt) when a selected set includes one current peer with one waiting project, one damaged file and one missing file. Use rollup for JSON. Neither includes note text. Review even aggregate counts before sharing. The deadlines command reports lead, remaining duration or overdue seconds. See the [expiry simulation](../examples/expiry.txt).

Run `next PEER --checksum CHECKSUM` for a suggested check. Compare the [recovery example](../examples/recovery.txt). It never grants a permission or starts work. If the hub is absent, use account-local commands in the [operator guide](../docs/operator.md). All helpers take the config argument even when they operate offline.
