# 13 · Read saved bookmarks while the exchange is offline

Proposed. A disconnected reader may still have all the local files needed for work.

Revalidating the hub on every command blocks unrelated local access. Let the bookmarks command depend only on local state.

All configurations in a local account share the same private bookmark collection. A saved path can become obsolete.

**Evidence to look for**

Register a folder, rename the exchange out of reach and launch the CLI in another process. The local mapping must still be available without recreating the hub.

Confirm the local folder before using it during an outage.

[Earlier decision](12-search.md)

## 13.02 · Inspect saved directories without contacting the provider

Stored paths can become unusable during an outage.

A path printed from JSON alone does not establish that a directory still exists.

Check a missing root, a regular file and an available directory with the hub offline. No local path should be printed.

## 13.03 · Resolve one offline project without listing the account

A local workflow should only request paths for its own project.

A moved folder replaced by a symlink can redirect a task to the wrong workspace.

Return one root, replace it with a link, and require the subsequent lookup to fail.

## 13.04 · Checkpoint the reviewed bookmark list before recovery

A mistaken removal can leave an offline user without a trusted location.

A single mutable backup allows a repeated command to erase the original evidence.

Save the same revision twice. The second call must preserve the first file and the exchange must remain empty.

## 13.05 · Restore an intact checkpoint only over reviewed local state

Recovery must check both the source backup and the state it will replace.

A valid backup alone is insufficient if another process has registered new projects.

Checkpoint a project, remove it and reject the obsolete revision. Restore with the current revision and verify the original location.

## 13.06 · Discard one private checkpoint after a verified recovery

Local path backups also carry sensitive information.

A bulk cleanup can destroy unrelated recovery points or evidence of corruption.

Refuse to discard a damaged file or a traversal argument. Remove only a verified checkpoint.
