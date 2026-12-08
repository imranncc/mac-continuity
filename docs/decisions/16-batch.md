# 16 · Register ready projects from one reviewed catalog

Proposed. File synchronization can finish without creating any local project references. Registering every project by hand repeats the same review.

Unattended import would let a peer change local state. One checksum authorizes the current catalog. Add complete projects, report waiting ones and reject the whole write on a collision.

A receiver must still review each new catalog. This keeps control local and allows a repeated request to pick up newly available folders.

**Evidence to look for**

Start with two projects and one missing directory. After it appears only that project should be added. A changed receipt or a collision on the second project must leave no partial write.

Compare the saved local directories with the intended workspaces before opening them.

[Earlier decision](15-delivery.md)
