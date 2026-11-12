# 10 · Require the prior receipt before replacing a peer snapshot

Proposed. Two writers can choose the same alias and overlook existing work.

Blind replacement is simple but loses the last visible copy. Compare the expected checksum under the writer lock and reject a missing prior version or unexpected file.

This checks a local observation only. It cannot arbitrate concurrent remote changes while a provider is offline.

**Evidence to look for**

Reject a missing receipt, mismatched checksum and disappeared file. With a correct receipt, a failed rename must still preserve the old bytes.

Before replacement, compare the previous checksum with a separately saved receipt.

[Earlier decision](09-selection.md)

## 10.02 · Preserve unfamiliar versions during replacement

A writer from another version may carry state the local one cannot interpret.

Digest equality alone can authorize overwriting an unsupported record.

Insert an additional field and recompute the checksum. The local writer must refuse to replace it.

## 10.03 · Detect a changed snapshot during receipt recovery

Recovery reads local evidence after an uncertain write.

A single stale read can produce a receipt for a version already replaced.

Simulate a different second checksum and verify recovery refuses to print the earlier receipt.

## 10.04 · Compare outgoing content without renewing its timestamp

The operator may only want to know if new work exists.

A republish can reset the lifetime of a stale selection.

Distinguish absent, identical and edited content without altering the previous file.

## 10.05 · Skip identical retries without extending freshness

A retry after a lost response should not imply a new observation.

Always reissuing the envelope can keep obsolete notes alive.

Advance the simulated clock. An identical conditional retry must return the original receipt and bytes.

## 10.06 · Stop a replacement when the writer clock moves backwards

An older issuance time makes new content appear superseded.

Silently clamping the timestamp hides a clock problem and may prolong freshness.

Publish at a fixed instant then step back by one second. Preserve the old receipt and reject the replacement.
