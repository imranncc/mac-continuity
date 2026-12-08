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

## 15.03 · Simulate a damaged note and a clean retransmission

An invalid transfer must remain distinguishable from a missing one.

A reader that only decodes JSON can accept a changed note with the earlier checksum.

Change one character on the receiving side. Expect invalid, then current after redelivery from the unchanged writer.

## 15.04 · Replay expiry boundaries without changing the computer clock

A clock change on one peer can expose old work or suppress a valid note.

Waiting on wall time makes exact lifetime checks unreliable.

At one second early, issuance, the lifetime boundary and one second beyond it, compare both state and text visibility with the expected transcript.

## 15.05 · Exercise two processes competing for the writer lock

The lock must coordinate independent interpreters using the same home.

A process-local mutex would let the second writer through.

A foreground child must defer while the parent holds the publication lock. A subsequent fresh process must succeed.

## 15.06 · Verify independent writer locks across synthetic homes

The workload boundary is the local account.

A single global lock would block a different account, while a shared bookmark directory would mix private paths.

Hold the first home lock and publish from a second synthetic home. Both must have distinct lock inodes and only the second peer should publish.

## 15.07 · Detect an older snapshot arriving after the expected one

A valid recent file can still be the wrong version after a provider replay.

Checking only the timestamp allows a later delivery to undo a newer handoff.

Deliver new, old and new snapshots under the same clock. The independently supplied receipt must report matched, different and matched.
