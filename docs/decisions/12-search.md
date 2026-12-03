# 12 · Find project and unassigned notes in a current handoff

Proposed. A useful conversation may have no associated project. Keep unassigned context discoverable without mixing it into a project search.

A persistent full-text index supports larger archives but creates another copy to secure and expire. Search one validated snapshot in memory.

Only the latest snapshot is searchable. Query text can enter shell history, so use a harmless term in a private terminal.

**Evidence to look for**

Search for the same word in two notes. Expect original positions 1 and 2 together, only 1 for the project and only 2 for unassigned context. Expiry must suppress both.

Confirm the output is appropriate before copying any text to another application.

[Earlier decision](11-status.md)

## 12.02 · Match equivalent accented spellings across accounts

Text exported by different tools may use decomposed accents.

Case folding alone misses canonically equivalent text.

Find an accented term supplied in decomposed form and preserve the original text.

## 12.03 · Separate a user request from a matching assistant reply

A reply that quotes a request can look like authorization.

A plain text search has no way to separate the author of a matching phrase.

Select only user rows from a repeated phrase and preserve their original positions.

## 12.04 · Return search positions without printing matching text

A reader can choose a relevant turn before exposing it on screen.

Normal search echoes every matching note and project name.

Match a project note using positions mode. Preserve only the row number and author role.

## 12.05 · Pin a numbered conversation result to the searched snapshot

A new delivery may reuse a position for different text.

Opening by index alone can reveal an unrelated private message.

Replace note one after searching. Refuse its old receipt and reject position zero.

## 12.06 · Keep sensitive search terms out of process arguments

Shell history and process listings can retain a command-line query.

Always requiring a positional term leaks that input even in positions mode.

Send a query over standard input and verify the masked result contains no search phrase.
