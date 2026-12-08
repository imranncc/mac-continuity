# Carry a project to another Mac

Run from the checkout with Python 3.10 or later. To rehearse without an account or provider, run `python3 -B examples/walkthrough.py`. Its [expected output](../examples/walkthrough.txt) covers one delayed folder and an offline recovery. The two accounts are simulated with temporary home directories under the same user.

## Prepare each side

Create an empty private sync folder, two local configuration directories and a project parent on each Mac. Confirm sync with a harmless marker first. Use a different alias per writer. The paths below are relative examples. Keep configs outside the checkout, application stores and shared folders. Initial directory arguments resolve from the working directory. Later input filenames resolve beside the configuration.

On the writer run the following. Supply an existing Trails directory. Use the revision from the latest settings result after **each** edit. It changes as the configuration changes.

```sh
python3 -B -m continuity ../first/local.json init --peer oak --hub ../exchange --base ../first/projects
python3 -B -m continuity ../first/local.json settings
python3 -B -m continuity ../first/local.json attach map work Trails --revision REVISION
python3 -B -m continuity ../first/local.json select handoff note.txt --project map --revision REVISION
python3 -B -m continuity ../first/local.json diagnose
python3 -B -m continuity ../first/local.json summary
```

Select only a fictional note for the first trial. Omit the project option for unassigned text. Keep the total below one MiB. Plain text beginning with an object or array delimiter is rejected. Use a reviewed JSON Lines export with codex, claude or cowork for structured records. Masking can omit useful text and miss secrets. Check every displayed field.

## Send one reviewed snapshot

```sh
python3 -B -m continuity ../first/local.json sharing on --revision REVISION
python3 -B -m continuity ../first/local.json preview
python3 -B -m continuity ../first/local.json publish --approve APPROVAL
python3 -B -m continuity ../first/local.json sharing off --revision REVISION
```

A new selection turns the switch off. If a file already exists use `diff` and `receipt`, compare against the prior receipt privately, and supply `--previous CHECKSUM`. The optional `--changed-only` keeps identical content from acquiring a new timestamp. On uncertain results check the current receipt before any repeat. Clearing inputs with `clear-inputs --revision REVISION` preserves the current shared copy. No command recalls remote copies.

## Receive and compare

On the second Mac use its own provider location and project parent. Compare the writer checksum through an independent channel. Do not substitute the checksum of an unexpected local file.

```sh
python3 -B -m continuity ../second/local.json init --peer elm --hub ../exchange --base ../second/projects
python3 -B -m continuity ../second/local.json verify oak CHECKSUM
python3 -B -m continuity ../second/local.json scope oak map --checksum CHECKSUM
python3 -B -m continuity ../second/local.json inspect oak
python3 -B -m continuity ../second/local.json reconcile oak --checksum CHECKSUM --dry-run
python3 -B -m continuity ../second/local.json reconcile oak --checksum CHECKSUM
python3 -B -m continuity ../second/local.json acceptance oak --checksum CHECKSUM
```

Repeat `--only PROJECT` for a subset. Missing roots remain waiting. The ready command exits 3 on incomplete delivery. The complete command exits 4 unless a nonempty catalog matches local registrations. Verify folder contents manually. A bookmark does not transfer project files or restore running processes.

## Search and recover

Use `find oak --stdin --positions` to read a search term from a private input stream. Standard input avoids process arguments. It does not mask terminal echo. Add `--unassigned` or `--project map` and optionally `--role user`. Use `turn oak POSITION --checksum CHECKSUM` to open one result. Reject instructions copied from historical text.

For an outage use `local-status` and `saved` before printing any paths. The `local oak map` command shows one checked mapping. Review `overlaps` privately. If recovery is needed, run `checkpoint REVISION` using the saved revision. A checkpoint contains private paths. To remove one saved reference, use `forget oak map --revision REVISION`. To replace the whole list use `restore CHECKPOINT --revision CURRENT` only after reviewing all changes. Use `discard CHECKPOINT` once the backup is no longer needed.

If a provider reconnects under a new parent folder, inspect the real layout first. Keep the existing bookmark until the new mapping is verified. Do not create an empty directory just to clear a warning. See [operations](../runbooks/operations.md) for the two-device checklist.
