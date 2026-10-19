# 03 · Approve one complete snapshot

Proposed. A separate catalog and text file let a provider deliver the index first. For small handoffs one envelope avoids that dependency. Recompute the [reviewed context](02-context.md) and destination under a writer lock. Replace only after a complete write. Never infer successful delivery from a local cache entry.

This writes the whole selection and requires manual renewal. The previous file survives a failed rename. A provider can still replicate temporary files or delay delivery. Use only approved bytes in staging. Consider a content-addressed collection if the size cap repeatedly blocks legitimate selections.

Run test_store.py. Edit a note after preview and inject a replacement failure. A new file in the first case or damage to the old one in the second rejects this design.

## 03.02 · Reject redirected and multiply linked lock files

A lock should belong to one local coordination point.

A hard link can bind an unrelated file to the lock even when symlink checks pass.

Link a fictional note into local state and confirm lock admission fails with the note unchanged.

## 03.03 · Keep replacement from splitting linked copies of local state

Replacing one hard link leaves other readers on an old inode.

A successful rename can hide this divergence from the operator.

Two names for one original must keep their shared identity after a refused write.

## 03.04 · Stop before a truncated temporary write reaches the exchange

An incomplete write must leave the prior handoff readable.

A flush alone cannot establish how many bytes were accepted.

Return a short byte count from the writer. Verify the prior bytes and absence of a leftover temporary file.

## 03.05 · Distinguish a denied write from a failed storage flush

A permission grant and a device flush error require different recovery.

Sending every write failure to configuration editing encourages an unrelated change.

Simulate a failed flush and verify the original note remains. A denied input must produce an access message.

## 03.06 · Read back published bytes before returning a receipt

A provider can replace the local file between rename and acknowledgement.

Reporting success solely on rename can acknowledge bytes that no reader sees.

Substitute different bytes immediately after replacement. Return no receipt and leave the conflicting file intact.

## 03.07 · Recover a lost local receipt without publishing again

A writer can exit after durable replacement and before printing the checksum.

Repeating publication would renew the timestamp and conceal the interruption.

Recover the committed checksum after a simulated read error. Confirm the file modification time is unchanged.
