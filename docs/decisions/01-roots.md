# 01 · Locate a project on a different account

Proposed. A sender directory can exist under a completely different parent on the receiver. Sharing an absolute path is convenient for a cloned account but leaks the account structure and can point to unrelated work.

Use one local base map and transmit only the alias and relative components. Reject traversal and linked descendants, including links that currently point inside the base. A renamed parent costs one config edit. A renamed project requires a new snapshot. Revisit the conservative character set with normalization and collision fixtures before supporting broader filenames.

Run test_config.py. A missing label waits and a link out of the project fails. Inspect a configuration with `python3 -B -m continuity CONFIG check`.

## 01.02 · Reject malformed project maps before resolving directories

Empty arrays can conceal a missing configuration section.

Treating arbitrary containers as dictionaries allows an empty list to look like an empty catalog.

Reject arrays in either mapping while allowing an empty project object.

## 01.03 · Keep workspace roots outside the incoming exchange

A peer controls the files under the hub.

A root inside that directory could resolve to a peer-created project.

Reject both the shared directory and a nested incoming directory as a base.

## 01.04 · Refuse a project that contains its own exchange

Project backup tools may recursively collect incoming notes.

Checking only the parent base misses an exchange placed inside an otherwise valid project.

Put the hub under the selected project and require resolution to stop.

## 01.05 · Distinguish a missing directory from an occupied path

A pending download can resolve a missing folder without fixing a file collision.

Reporting waiting for both makes an impossible registration look transient.

A missing folder waits. A text file at the same path raises an error.

## 01.06 · Reject repeated project roots at the sender

Two equal entries can inflate readiness counts and prevent registration.

Deduplicating silently changes a reviewed selection.

Reject the repeated pair but permit equal relative names under different labels.

## 01.07 · Explain which part of a local mapping is missing

A reader needs to know whether to configure a label or wait for a folder.

Dumping resolved absolute paths would reveal the account layout.

Return separate unmapped, base-missing and folder-missing states with no local paths.
