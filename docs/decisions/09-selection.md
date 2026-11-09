# 09 · Reject ambiguous selections and empty conversation exports

Proposed. A wrongly labeled export can silently replace a useful handoff with an empty one.

A permissive parser keeps the last repeated setting. Reject repeated JSON fields before interpreting consent and reject duplicate resolved filenames.

An intentionally empty export must be removed from the selection. A project-only catalog remains possible with an empty input list.

**Evidence to look for**

Supply opposing publish flags, select a file twice through equivalent paths and select an export containing only tool events. Each must fail before replacement.

Review the preview for missing rows even when a file produces some valid messages.

[Earlier decision](08-setup.md)

## 09.02 · Apply strict decoding to receipts and local state

Configuration and receipt readers must agree on JSON semantics.

A permissive secondary reader can accept a repeated key or a non-finite numeric constant.

Refuse duplicate receipt fields and a nonstandard numeric literal.

## 09.03 · Keep local config and private state out of handoffs

A text selector can point to a settings file or a second name for a private note.

Suffix checks alone cannot identify a linked input.

Reject the configuration itself, the local bookmark location and a hard-linked draft.

## 09.04 · Stop structured exports from bypassing message filtering

A raw conversation labeled as a handoff would skip channel filtering.

Guessing a provider from filenames can misread legitimate text. Reject structured prefixes for plain notes.

An export beginning with an object cannot pass as a handoff. A short prose draft remains eligible.

## 09.05 · Validate a new note before changing the local selection

A partial export should not disable a valid configuration.

Editing the config first can leave the user unable to preview the preceding selection.

Reject an invalid format without changing the config, then add a valid note with publication disabled.

## 09.06 · Clear selected notes without touching originals or shared files

Consent to share future notes can end independently of project mapping.

Deleting local notes or remote history as a side effect would lose user data.

Clear the selection, preserve the draft and existing shared file and require publishing to remain off.
