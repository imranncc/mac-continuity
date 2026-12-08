# 17 · Check catalog retries through the command line

Proposed. A working Python helper does not prove that a new shell process reloads local state or that the CLI routes a receipt correctly.

Test the public command with a real temporary config and separate processes. Keep actual provider observations in a distinct device checklist.

This exercises local persistence. It cannot measure provider latency, grant macOS permissions or confirm behavior on another account.

**Evidence to look for**

An invalid receipt must exit unsuccessfully without revealing the home path. The next three processes must report waiting, added and unchanged in that order.

Use the two-direction table in the operations guide with fictional projects and record only observed results.

[Earlier decision](16-batch.md)

## 17.02 · Report registration separately from successful delivery

A file can arrive before any of its projects have been registered.

The expected checksum establishes only delivery, even when every folder exists.

Observe a matched receipt and one new project, reconcile it, then require one unchanged mapping in a fresh process.

## 17.03 · Bound catalog acceptance to two snapshot reads

A large project list should not reparse its entire payload once per project.

A per-project read loop makes cost grow quadratically and can mix versions.

Count the reads for forty unavailable projects. Require two observations and discard results if the closing state changed.

## 17.04 · Check for missing and unexpected projects before adoption

Two catalogs with equal totals can describe completely different work.

A count-only acceptance check lets one substitution pass unnoticed.

Ask for the wrong project in a one-project catalog. Report one missing and one unexpected without returning names.

## 17.05 · Gate project work on a nonempty registered catalog

A projectless handoff is useful but cannot establish project readiness.

An empty loop over project names would report success for a notes-only snapshot.

Expect exit 4 for projectless data and zero only after a matching project registration.

## 17.06 · Suggest the next recovery check without performing it

A stale receipt calls for a different remedy than a missing directory.

Automatically republishing or creating an empty directory can conceal the actual problem.

Compare the five-step recovery transcript from a missing snapshot through local registration. Only the explicit registration may write bookmarks.

## 17.07 · Rehearse first use through delayed pickup and offline restore

The setup guide must work when an operator never edits a JSON file.

Testing individual helpers can miss stale config revisions and commands that inadvertently require the hub.

Run the full guide in separate processes. Match the four-line transcript and leave no account data outside temporary homes.
