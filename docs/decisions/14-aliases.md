# 14 · Detect duplicate bookmark directories by filesystem identity

Proposed. A case-insensitive volume may resolve distinct path strings to one directory.

String comparisons are cheap but miss aliases. Compare device and inode for existing directories at registration time.

Inspecting existing bookmarks can require local filesystem access. Missing directories are ignored for identity checks and earlier names remain reserved.

**Evidence to look for**

Resolve two spellings of the same directory through its parent. They must collide. An absent older directory must not block an unrelated registration.

Check case variants on a case-insensitive test volume and confirm removable disks are mounted.

[Earlier decision](13-offline.md)

## 14.02 · Recheck a selected directory immediately before identity lookup

A folder can be replaced after initial root resolution.

Following a newly installed link records a different directory from the one the reader reviewed.

Change a selected directory to a link just before the identity check. Reject the registration.
