# 05 · Keep the receiving application independent

Proposed. Native project import would reduce clicks but couples discovery to an installed application's version, permissions and write semantics. Save a private local bookmark only after rechecking [freshness and availability](04-read.md) against the reviewed checksum.

Repeat the same registration safely. Refuse automatic reassignment when a mapping changes. A bookmark can outlive a directory, so check it before use. Consider an optional native adapter only with documented version support, explicit consent and tests for retries after a lost acknowledgement.

Run test_bookmarks.py. Two requests must create one mapping. Changing the receiver base must leave the original intact.

## 05.02 · Refuse bookmark files readable by other accounts

Local paths should remain private even after a restore from backup.

A private directory does not guarantee a restored file has safe metadata.

A restored file with group read access must fail until its permissions are restricted.

## 05.03 · Protect registrations from malformed local bookmarks

A damaged list can conceal an earlier mapping.

Resetting to an empty dictionary would discard valid bookmarks alongside the corrupt one.

Try to register into a file with a relative directory. Reject it and preserve the original bytes.

## 05.04 · List bookmark counts without printing private paths

The operator needs a reference for recovery without exposing account directories.

Printing every path just to identify a saved key unnecessarily reveals local names.

Report the project key, root count and revision. The directory string must be absent.

## 05.05 · Remove one reviewed bookmark without deleting project files

A moved directory should not require hand-editing private JSON.

Removing by name alone can discard a newer mapping after another process changes the file.

Reject an obsolete revision, remove the intended key with a fresh revision and retain the folder and sibling entry.

## 05.06 · Preview changed project locations before registration

A changed base can make an old bookmark misleading.

Automatically reassigning the bookmark would move the user without review.

Resolve one project under two different roots and report a move without changing the first bookmark.
