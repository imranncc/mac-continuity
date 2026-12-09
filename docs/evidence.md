# What the handoff tests establish

A current file can still describe the wrong version. In the delayed delivery demo the reader saw “Bridge closed” after the writer had already published “Bridge reopened”. The reader saw the replacement only after the second copy. The return message was “Map updated”. For a time-sensitive handoff, compare the expected receipt before relying on the note.

The [decision and test map](test-map.md) connects each design choice to the test methods that exercise it. The [operator guide](operator.md) explains how to use the commands.

## Observed coverage

| Environment | Observed result | Boundary |
|---|---|---|
| Local Python 3.14.2 and 3.13.7 | The same 133 tests passed and the three demos produced identical output. | Two temporary homes shared one operating-system account. |
| macOS CI with Python 3.10 and 3.14 | The suite and demo steps succeeded in both jobs for the reviewed source. | The [workflow](../.github/workflows/replay-handoff.yml) runs local fixtures on a runner. |
| Separate devices and accounts | Unverified | Use the [two-device procedure](../runbooks/operations.md) before claiming live delivery. |

The walkthrough added one project immediately and a second after its folder appeared. Both matched the receiving bookmarks. The reader then recovered its saved references with the exchange offline. This checks local state recovery. It does not restore missing project files.

## Reproduce a failure boundary

From the repository root, run these checks with the Python standard library.

```sh
python3 -B examples/delivery.py
python3 -B -m unittest discover -s tests -p 'test_phase_16.py' -k test_drift -v
python3 -B -m unittest discover -s tests -p 'test_batch.py' -k test_conflicting_batch -v
```

The first test changes the local bookmark view between inspection and persistence. The second assigns two project names to the same folder. Both require the operation to stop with no partial registration. The final read narrows the opportunity for a conflicting edit. A writer that ignores the lock can still race it.

## Did the tests catch broken behavior?

Each of these faults was introduced independently in a disposable copy. Each selected test produced an assertion failure. The unmodified suite passed. These 14 checks reuse existing tests and do not increase the suite count.

| Deliberate fault | Test that caught it |
|---|---|
| Include delegated turns | [`test_sidechain`](../tests/test_phase_02.py#L5) |
| Ignore the combined input size limit | [`test_budget`](../tests/test_phase_02.py#L42) |
| Allow a changed note under old approval | [`test_edited_handoff`](../tests/test_store.py#L53) |
| Accept a short write | [`test_short_write`](../tests/test_phase_03.py#L26) |
| Expire a snapshot exactly at its permitted age | [`test_clock`](../tests/test_receive.py#L31) |
| Accept one missing root in a multi-root project | [`test_partial_mapping`](../tests/test_receive.py#L65) |
| Release the foreground lock on process replacement | [`test_exec`](../tests/test_guard.py#L32) |
| Rewrite bytes during an unchanged retry | [`test_changed_only`](../tests/test_phase_10.py#L42) |
| Mix project and unassigned search results | [`test_scope`](../tests/test_find.py#L10) |
| Write before checking local edits | [`test_drift`](../tests/test_phase_16.py#L59) |
| Skip registration readback | [`test_readback`](../tests/test_phase_16.py#L78) |
| Persist each project before checking the whole batch | [`test_conflicting_batch`](../tests/test_batch.py#L30) |
| Compare only the number of projects | [`test_expected`](../tests/test_phase_17.py#L38) |
| Treat an empty catalog as complete | [`test_complete`](../tests/test_phase_17.py#L45) |
