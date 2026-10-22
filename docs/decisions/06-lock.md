# 06 · Tie exclusion to the foreground process

Proposed. A marker file needs stale-owner detection after a crash. A nonblocking advisory lock follows the inherited descriptor and lets the caller see the command's exit status. Host checks are optional because many environments lack simulator tools.

This covers participating programs under one account. Detached processes and programs that close inherited descriptors break the lifetime assumption. Use a supervisor if workloads must detach. The [publication lock](03-write.md) remains independent so a long job cannot prevent a handoff.

Run test_guard.py. The replacement process tries to acquire its own lock again and exits with a distinct result on contention. A failed launch must free the descriptor.
