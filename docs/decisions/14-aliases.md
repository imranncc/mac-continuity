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

## 14.03 · Require review when a saved directory becomes a regular file

A name can survive the disappearance of its project.

Using the replacement file as a valid directory identity can conceal a broken registration.

An occupied earlier bookmark must stop registration while a truly absent one remains recoverable.

## 14.04 · Report nested workspaces separately from duplicate folders

A monorepo and an intentional subproject can coexist.

Rejecting every prefix overlap treats independent subprojects as duplicate registrations.

Report a parent and child as nested while reporting an identical directory as the same. Omit the paths.

## 14.05 · Apply current identity rules to older checkpoints

Restoring data can reintroduce aliases that current registration rejects.

Checking the digest alone preserves bytes without validating the new volume layout.

An intact checkpoint with two names for one folder must not replace the current map.

## 14.06 · Stop registration when an older bookmark is redirected

A local operator must investigate a redirected saved path before adding more roots.

Following the link while comparing identities can reserve an unrelated location.

Create a link as a prior bookmark and an unrelated candidate. Block the new registration without resolving the redirected target.
