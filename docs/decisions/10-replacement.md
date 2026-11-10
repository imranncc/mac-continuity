# 10 · Require the prior receipt before replacing a peer snapshot

Proposed. Two writers can choose the same alias and overlook existing work.

Blind replacement is simple but loses the last visible copy. Compare the expected checksum under the writer lock and reject a missing prior version or unexpected file.

This checks a local observation only. It cannot arbitrate concurrent remote changes while a provider is offline.

**Evidence to look for**

Reject a missing receipt, mismatched checksum and disappeared file. With a correct receipt, a failed rename must still preserve the old bytes.

Before replacement, compare the previous checksum with a separately saved receipt.

[Earlier decision](09-selection.md)
