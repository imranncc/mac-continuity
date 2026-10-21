# 05 · Keep the receiving application independent

Proposed. Native project import would reduce clicks but couples discovery to an installed application's version, permissions and write semantics. Save a private local bookmark only after rechecking [freshness and availability](04-read.md) against the reviewed checksum.

Repeat the same registration safely. Refuse automatic reassignment when a mapping changes. A bookmark can outlive a directory, so check it before use. Consider an optional native adapter only with documented version support, explicit consent and tests for retries after a lost acknowledgement.

Run test_bookmarks.py. Two requests must create one mapping. Changing the receiver base must leave the original intact.

## 05.02 · Refuse bookmark files readable by other accounts

Local paths should remain private even after a restore from backup.

A private directory does not guarantee a restored file has safe metadata.

A restored file with group read access must fail until its permissions are restricted.
