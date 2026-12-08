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
