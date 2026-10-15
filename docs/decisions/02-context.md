# 02 · Choose the smallest useful context

Proposed. A live scan keeps an archive complete but can include a tool payload or a private aside. Select text files and explicit exports beside the local config instead. Prefer one short handoff. Review the complete result before it leaves the machine.

The parser skips non-text blocks and non-final channels. A repeated record ID contributes only its first eligible row. A torn line blocks publication because silently dropping the last answer can invert a decision. The trade-off is an extra export step and no incremental archive. Revisit if a trusted exporter can supply a stable range and an explicit selection receipt.

Run test_context.py with [the root rules](01-roots.md). Compare visible text, tool blocks, duplicates and a truncated record.

## 02.02 · Exclude delegated turns from selected conversations

A single export can mix the main conversation with delegated work.

Checking the user role alone includes unrelated side conversations.

Retain the main row and exclude delegated turns marked at either level.

## 02.03 · Stop on conflicting versions of one message

Two different texts with one ID leave the intended correction unclear.

Keeping the first row silently drops a potentially important revision.

Coalesce exact repeats but stop when a repeated ID changes its text.

## 02.04 · Screen compatibility characters and hidden formatting

A visually familiar word can use a different Unicode spelling.

A raw pattern check misses full-width characters and invisible separators.

Withhold both disguised examples and preserve ordinary accented prose.

## 02.05 · Withhold pasted headers and terminal escape sequences

A handoff may contain a copied request or terminal transcript.

Dropping one line can leave a continuation line containing sensitive context.

Suppress the entire message for a header or escape and retain an ordinary multiline note.

## 02.06 · Cap combined input bytes before selecting messages

Many small exports can exceed the intended review budget.

Checking only the final message list permits large inputs that collapse into short omissions.

Two individually valid files with a combined size over one MiB must stop even after masking.

## 02.07 · Count withheld and unassigned notes before opening a preview

A quick privacy check should fit in a shared terminal.

Printing the full snapshot just to count omissions exposes titles and paths.

Count one omitted unassigned note without printing its text, alias or filename.
