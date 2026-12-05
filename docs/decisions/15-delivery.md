# 15 · Rehearse a delayed update and a reply across separate folders

Proposed. Two homes reading the same file always agree immediately. That hides the delay between a local write and delivery.

Copy one reviewed snapshot at a time between two fictional exchanges. Compare receipts, check a wrong previous receipt, search before and after delivery and send a reply.

A current timestamp can still describe the previous version. For time-sensitive work compare the expected receipt. The demo cannot establish network behavior.

**Evidence to look for**

The reader should report missing, then Bridge closed while the update waits, Bridge reopened after the copy and Map updated on the return path.

Repeat with a real provider and clean accounts before claiming delivery across devices.

[Earlier decision](14-aliases.md)

## 15.02 · Model an interrupted transfer without exposing partial bytes

A delayed file provider may write a temporary copy before switching versions.

Writing into the live target destroys the last readable note on interruption.

Stop midway through the copy. The old target must remain readable and no temporary directory should survive.
