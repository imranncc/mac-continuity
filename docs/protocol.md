# Exchange contract v1

A local config selects files → the preview constructs a snapshot → the writer replaces one peer file → a sync provider delivers bytes → the reader validates and resolves roots → an explicit registration stores paths locally.

| Field | Meaning |
|---|---|
| peer | Lowercase alias beginning with a letter, then letters, digits, underscore or dash. Limit 48 characters. Use the same rule for base and project keys. |
| hub | Existing dedicated directory outside local state. Each peer owns one ALIAS.continuity.json file. |
| bases | Local mapping from common labels to physical directories. Use separate labels for different parent folders. |
| projects | Map of alias to a nonempty array of base and relative pairs. Paths use slash separators, up to 16 components, each 1–80 ASCII characters beginning with a letter or digit, followed by letters, digits, spaces, dot, underscore or dash. Linked descendants are refused. |
| inputs | Optional list of file, format and project triples. Set project to null for projectless notes. Keep the list small. |
| publish | Only the JSON boolean true permits publication. Omission disables it. |
| ttl | Receiver freshness window in seconds, from 1 to 2592000. Default 86400. |

Each input is a regular UTF-8 file up to 1 MiB. Use only hand-selected, sanitized exports. A handoff or memory file is one plain text note. For codex use response_item message rows as in [turns.jsonl](../examples/turns.jsonl). For claude or cowork supply JSON Lines such as the following.

```json
{"type":"assistant","message":{"content":[{"type":"text","text":"Use the dotted legend."}]}}
```

Rows retain input order. Only user and assistant text with absent, null or final channel is eligible. Tool blocks and selected wrappers are skipped. Repeated IDs within a file keep the first eligible row. Partial JSON fails the preview. An input that yields no visible rows blocks publication. Duplicate JSON keys and repeated input files are rejected. The filter can omit ordinary prose and miss secrets.

## On disk

The snapshot contains version 1, peer, projects and notes. Each note has project, role and text. The snapshot limit is 1 MiB minus 512 bytes. The preview approval is SHA-256 over the JSON array of resolved hub string and snapshot. The publisher recomputes it inside a local lock. Approval can be reused for identical content. It grants no identity assurance.

The envelope contains payload and checksum. Payload contains snapshot and issued, an integer Unix time in seconds. Checksum covers payload. Both digests use ASCII JSON with sorted keys, compact separators and no NaN as produced by Python. The timestamp and checksum are added during publication. Each explicit publication renews freshness, even if the selected text is old.

Replacement flushes a private temporary file in the hub and uses a local rename. Cloud visibility, durability after power loss and conflict resolution depend on the provider. The reader rejects malformed content, wrong peers and unsupported versions. Missing, future and stale results suppress notes. An age exactly equal to ttl remains current. Waiting projects can still display context.

State under `~/.workspace-continuity` is private to the local account. Bookmarks map peer/project to absolute local directories. Repeated registration of an identical mapping is a no-op. Overlapping saved paths and changed mappings require manual reconciliation. Bookmarks do not follow later changes automatically.

## Replacing a previous handoff

A CLI preview also reports `previous`. When it is null, omit the previous checksum. Otherwise compare it to your last publication receipt and add `--previous CHECKSUM` to publish only if it matches. Missing, corrupted or changed files stop replacement. A locally observed checksum cannot serialize simultaneous writes on different devices. Keep one writer per alias.
