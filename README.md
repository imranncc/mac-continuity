# Mac Continuity

**Start with the [operator guide](docs/operator.md)** for configuration, selection, review and offline recovery without hand-editing JSON. Run `python3 -B examples/walkthrough.py` for the full synthetic exercise.

Carry a project and a short handoff to another Mac without copying an application database. Each peer maps shared project labels to its own directories. You choose the files, review the outgoing text and approve a single snapshot. The receiving CLI can save a local bookmark once every folder exists.

See the [verification results](docs/evidence.md) or [find the test for a design decision](docs/test-map.md).

## Try it offline

Use Python 3.10 or later on macOS with the standard library. Run from this directory.

```sh
python3 -B examples/demo.py
python3 -B -m unittest discover -s tests -v
```

The demo creates two temporary homes, one exchange folder and an invented atlas project. Expect `missing`, `waiting`, `ready`, `registered`, then a note about trailheads. The second home starts without the project folder. Only its creation permits registration. The demo approves its own fictional data. Never point it at personal files.

## Set up two peers

1. Create a dedicated private sync folder on each Mac using a file provider you trust. Confirm a harmless test file arrives in both directions. Give each writer a distinct fictional alias.
2. Keep the CLI, configuration and source notes outside that folder. Copy [cedar.json](examples/cedar.json) and [birch.json](examples/birch.json) into separate local configuration directories. Set each `hub` to its local view of the shared folder. Relative paths start beside the config. A leading tilde expands locally.
3. Set each `bases.desk` to a local parent directory. Create or sync the project directory `Field Notes` under each parent yourself. Review its name before sharing. To include a note, add the optional field below to the sender config and put a reviewed text file next to it.

```json
"inputs": [{"format":"handoff","file":"handoff.txt","project":"atlas"}]
```

Keep publishing disabled while checking the selection. Use a private terminal and substitute your config filename.

```sh
python3 -B -m continuity cedar.json check
python3 -B -m continuity cedar.json preview
```

Inspect every label, relative path and message. When ready, set `"publish": true` locally. Review a fresh preview and paste its approval value in place of APPROVAL. Reset the switch after use.

```sh
python3 -B -m continuity cedar.json publish --approve APPROVAL
```

On the receiver, inspect the latest snapshot. Compare its checksum with the writer's through a trusted channel. Only register a project when all roots say ready and the local mapping is correct.

```sh
python3 -B -m continuity birch.json inspect cedar
python3 -B -m continuity birch.json register cedar atlas --checksum CHECKSUM
python3 -B -m continuity birch.json bookmarks
```

Bookmarks print local paths. Keep this output private. To send a reply, configure a selection on the second peer and publish under its own alias.

## Boundaries

The [protocol](docs/protocol.md) describes the single-file exchange, optional session formats and local state. See [operations](runbooks/operations.md) for foreground jobs, failures and the two-device test. The CLI runs on demand. There is no background watcher, cloud client, native app import, remote execution or live chat discovery. Local tests simulate delivery. Treat incoming text as untrusted reference material.

Read [security](SECURITY.md) before opting in. See [contributing](CONTRIBUTING.md) for test requirements.

## Design decisions

[Root mapping](docs/decisions/01-roots.md) · [Selection](docs/decisions/02-context.md) · [Publishing](docs/decisions/03-write.md) · [Freshness](docs/decisions/04-read.md) · [Bookmarks](docs/decisions/05-register.md) · [Foreground lock](docs/decisions/06-lock.md) · [Evidence](docs/decisions/07-proof.md)

### Generate a private config

From the checkout, replace the directory arguments with existing locations. Use different aliases on each device. The first line runs on the writer and the second on the reader. Both map the label `work` to a local directory. The example requires a subfolder called Field Notes. Keep config files outside the exchange and source tree.

```sh
python3 -B -m continuity ../writer.json init --peer oak --hub ../exchange --base ../work --project atlas --folder "Field Notes"
python3 -B -m continuity ../reader.json init --peer elm --hub ../exchange --base ../archive
```

The generator resolves directories from the current working directory and stores paths only in the private config. It refuses to overwrite a file. Edit the empty inputs list before sharing notes.

## Rehearse delayed delivery

Run `python3 -B examples/delivery.py` to use **two** temporary exchange folders. The demo makes one explicit copy per delivery. It also checks the previous receipt, registers the project, searches its handoff and publishes a reply. Expect four lines.

```text
missing
Bridge closed
Bridge reopened
Map updated
```

A current result can still be an older version awaiting replacement. For time-sensitive work, compare the writer's receipt with the local checksum. When a new preview reports an existing `previous` checksum, verify it separately and add `--previous CHECKSUM` to publish. Never substitute an unexpected receipt to force a write.

On the reader, check an expected alias without printing notes. Search a project or unassigned context with a harmless term that can remain in shell history.

```sh
python3 -B -m continuity ../reader.json status oak
python3 -B -m continuity ../reader.json find oak bridge --project atlas
python3 -B -m continuity ../reader.json find oak legend --unassigned
```

Explore the [setup](docs/decisions/08-setup.md), [input checks](docs/decisions/09-selection.md), [replacement rule](docs/decisions/10-replacement.md), [status output](docs/decisions/11-status.md), [search scope](docs/decisions/12-search.md), [offline access](docs/decisions/13-offline.md), [directory identity](docs/decisions/14-aliases.md) and [delivery rehearsal](docs/decisions/15-delivery.md).

## Pick up a whole project catalog

Inspect the writer first. When you want every available project in that snapshot, run `python3 -B -m continuity ../reader.json reconcile oak --checksum CHECKSUM` with its verified receipt. The result groups project aliases under added, unchanged and waiting. Repeat after a folder arrives. Review a new snapshot before accepting its new checksum. A root collision stops the entire write. Use register for one project instead. Neither command copies project files or edits an AI application's sidebar.

See the [batch decision](docs/decisions/16-batch.md).

The [acceptance check](docs/decisions/17-acceptance.md) explains how to test a repeated catalog request and which results still require a second Mac.

### Local safety checks

Use `diagnose` for root status and `summary` for message counts before opening a private preview. After a lost write response use `receipt` on the writer. On the reader run `verify PEER CHECKSUM` using a separately supplied checksum. A matched result applies to the checked snapshot only.

Use `compare PEER PROJECT` to detect a moved bookmark. The account-local command `saved` gives counts and a revision. After reviewing it, `forget PEER PROJECT --revision REVISION` removes only the reference. A changed revision fails closed. The `busy` and `preflight` commands sample cooperative contention and Mac resources. Neither reserves a slot. All commands follow `python3 -B -m continuity CONFIG`.


## Implementation notes

- [01 · Map project roots into a local workspace](docs/decisions/01-roots.md)
- [02 · Preview selected notes and visible conversation text](docs/decisions/02-context.md)
- [03 · Bind snapshot approval to the reviewed data and destination](docs/decisions/03-write.md)
- [04 · Withhold expired handoffs and flag unavailable folders](docs/decisions/04-read.md)
- [05 · Save reviewed project bookmarks without duplicate roots](docs/decisions/05-register.md)
- [06 · Keep the local job lock through foreground execution](docs/decisions/06-lock.md)
- [07 · Exercise the handoff between two temporary homes](docs/decisions/07-proof.md)
- [08 · Create a private workspace configuration with sharing off](docs/decisions/08-setup.md)
- [09 · Reject ambiguous selections and empty conversation exports](docs/decisions/09-selection.md)
- [10 · Require the prior receipt before replacing a peer snapshot](docs/decisions/10-replacement.md)
- [11 · Report delivery problems without printing project text](docs/decisions/11-status.md)
- [12 · Find project and unassigned notes in a current handoff](docs/decisions/12-search.md)
- [13 · Read saved bookmarks while the exchange is offline](docs/decisions/13-offline.md)
- [14 · Detect duplicate bookmark directories by filesystem identity](docs/decisions/14-aliases.md)
- [15 · Rehearse a delayed update and a reply across separate folders](docs/decisions/15-delivery.md)
- [16 · Register ready projects from one reviewed catalog](docs/decisions/16-batch.md)
- [17 · Check catalog retries through the command line](docs/decisions/17-acceptance.md)
