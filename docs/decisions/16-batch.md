# 16 · Register ready projects from one reviewed catalog

Proposed. File synchronization can finish without creating any local project references. Registering every project by hand repeats the same review.

Unattended import would let a peer change local state. One checksum authorizes the current catalog. Add complete projects, report waiting ones and reject the whole write on a collision.

A receiver must still review each new catalog. This keeps control local and allows a repeated request to pick up newly available folders.

**Evidence to look for**

Start with two projects and one missing directory. After it appears only that project should be added. A changed receipt or a collision on the second project must leave no partial write.

Compare the saved local directories with the intended workspaces before opening them.

[Earlier decision](15-delivery.md)

## 16.02 · Preview catalog additions without writing bookmarks

A full catalog can contain projects the operator did not intend to adopt.

Blind batch registration gives no chance to inspect ready candidates.

Compare the dry-run candidate set to the actual additions and require an empty bookmark map before acceptance.

## 16.03 · Restrict a batch to explicitly named projects

One catalog may span unrelated workspaces.

Treating a misspelled filter as an empty selection could import every project.

Reject an unknown alias, then register only the requested folder from two available projects.

## 16.04 · Revalidate the peer receipt before committing a batch

Catalog validation and local persistence occur at different times.

A replacement after initial inspection could register a project the current catalog no longer contains.

Return a second snapshot with a different receipt during one operation. The earlier candidate must not reach disk.

## 16.05 · Preserve out-of-band bookmark edits during registration

An operator may repair the file with a tool that ignores advisory locks.

An unconditional final rename could discard that repair.

Inject a different local map on the final read and confirm the writer aborts before replacement.

## 16.06 · Acknowledge registrations only after reading them back

A write failure may leave the old file present.

Returning a computed addition list alone cannot prove that another reader will see it.

Simulate a replacement that returns without writing. Require an uncertain result and a clean subsequent retry.
