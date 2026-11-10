# 04 · Distinguish availability from freshness

Proposed. A successful open does not establish currency. Provider timestamps may change during download. Validate the [envelope](03-write.md) and compare writer issuance with a receiver-defined lifetime. Withhold text for future or expired files. Require every mapped directory before offering registration.

Clock skew can block an otherwise useful handoff. A checksum cannot distinguish a malicious replacement or a replay within the window. Consider authenticated sequence numbers if peers cease to share a trust boundary.

Run test_receive.py. At a 30 second lifetime, age 30 is readable and age 31 is stale. A valid checksum with the wrong peer must still fail.

## 04.02 · Reject extra fields outside the approved snapshot

An unchecked sibling field can carry an unreviewed second data channel.

A reader that checks only the payload digest silently accepts extra envelope keys.

Add a second unverified field without disturbing the checksum. Inspection must fail.

## 04.03 · Reject dangling peer links before reporting missing data

A broken symlink and a file still in transit need different remedies.

An existence check alone treats both as absent and can mask a later redirect.

A link to a nonexistent file must fail. Removing the link must restore the missing state.

## 04.04 · Validate sender root uniqueness again on receipt

A remote writer may use another version of the schema.

Relying on local sender checks can mark a duplicated project ready.

Build a checksum-valid snapshot with duplicate roots. Inspection must reject it before availability calculation.

## 04.05 · Screen incoming text even when the sender skips filtering

The checksum is public and can be recomputed by a peer.

Accepting any valid string would bypass the local disclosure rule.

Construct a valid envelope containing a raw sensitive marker and confirm the note is never returned.

## 04.06 · Compare delivery with an independent writer receipt

A current file can still be older than the one a writer just sent.

Accepting freshness alone can send a reader to an obsolete decision.

Check both matching and mismatched receipts. Neither result should expose notes or the received receipt.
