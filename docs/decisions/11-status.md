# 11 · Report delivery problems without printing project text

Proposed. A reader needs to separate a permission failure from a missing file or a damaged record.

Opening each full snapshot exposes more context than diagnosis requires. Query explicit peer aliases and return independent states and counts.

A summary omits titles and cannot identify a wrong project on its own. It reports the local provider view.

**Evidence to look for**

Mix one missing, one malformed and one current peer. The current peer must survive. Inject a permission failure and check that neither the exception nor project fields escape.

Confirm permission behavior on an actual test folder before relying on unattended checks.

[Earlier decision](10-replacement.md)

## 11.02 · Summarize multiple peers without including their aliases

Support requests need counts rather than complete status output.

Even a checksum or project count per peer may identify a particular installation.

Aggregate a current and a missing peer. Return only total peers, state counts and waiting count.

## 11.03 · Prepare a reproducible text report for a mixed delivery failure

A maintainer should be able to reproduce a support report without collecting a real catalog.

Raw provider output can include paths and private exception details.

Compare a fictional three-peer report byte for byte with the checked-in text example.

## 11.04 · Expose a read-only readiness result to local scripts

Automation should stop when even one expected peer is incomplete.

The diagnostic status command succeeds when it accurately reports missing data.

Check exit 3 for a missing directory and zero after it appears. Neither run should print shared content.

## 11.05 · Report clock skew separately from overdue handoffs

A clock ahead of the receiver cannot be fixed by extending the lifetime.

A single negative countdown conflates future times and expired data.

At fixed times report a three-second lead, zero remaining on the boundary and a one-second overrun.
