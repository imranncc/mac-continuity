# 01 · Locate a project on a different account

Proposed. A sender directory can exist under a completely different parent on the receiver. Sharing an absolute path is convenient for a cloned account but leaks the account structure and can point to unrelated work.

Use one local base map and transmit only the alias and relative components. Reject traversal and linked descendants, including links that currently point inside the base. A renamed parent costs one config edit. A renamed project requires a new snapshot. Revisit the conservative character set with normalization and collision fixtures before supporting broader filenames.

Run test_config.py. A missing label waits and a link out of the project fails. Inspect a configuration with `python3 -B -m continuity CONFIG check`.
