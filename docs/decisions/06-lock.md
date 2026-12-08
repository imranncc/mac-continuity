# 06 · Tie exclusion to the foreground process

Proposed. A marker file needs stale-owner detection after a crash. A nonblocking advisory lock follows the inherited descriptor and lets the caller see the command's exit status. Host checks are optional because many environments lack simulator tools.

This covers participating programs under one account. Detached processes and programs that close inherited descriptors break the lifetime assumption. Use a supervisor if workloads must detach. The [publication lock](03-write.md) remains independent so a long job cannot prevent a handoff.

Run test_guard.py. The replacement process tries to acquire its own lock again and exits with a distinct result on contention. A failed launch must free the descriptor.

## 06.02 · Defer when the selected simulator has shut down

A reuse request may outlive its intended device.

Continuing after a shutdown can let tooling boot a different simulator.

A probe with no live device must reject an explicit reuse identifier but allow an ordinary idle check.

## 06.03 · Hold work while devices are changing state

A matching identifier does not guarantee a device is ready.

Treating a booting device like an idle booted one can overlap another launch.

A matching booting simulator must still block admission.

## 06.04 · Explain failed Mac admission checks without device identifiers

A user needs to know which condition stopped work.

Returning raw tool diagnostics can leak device identifiers. Missing probes must fail closed.

Model pressure, an active build and a missing probe. Expect distinct safe reasons with no command output.

## 06.05 · Check foreground contention from another process

A lock file can remain after its owner exits.

Using file existence as a busy signal permanently blocks later work.

Hold the descriptor while a child checks it. After release a new child must report idle even though the file remains.

## 06.06 · Prevent nested launches after a child closes inherited files

Some executors close descriptors before starting another command.

The descriptor lock alone cannot identify a nested invocation after that point.

With a simulated inherited marker and no descriptor, reject the nested launch. A failed fresh launch must restore the environment.
