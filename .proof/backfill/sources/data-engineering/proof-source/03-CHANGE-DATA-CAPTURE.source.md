---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 03-CHANGE-DATA-CAPTURE.md or promote .proof/backfill/sources/data-engineering/proof-source/03-CHANGE-DATA-CAPTURE.source.md after review"
proof_original: "03-CHANGE-DATA-CAPTURE.md"
proof_repair_command: "proof backfill 03-CHANGE-DATA-CAPTURE.md --output-source .proof/backfill/sources/data-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:data-engineering:change-data-capture
kind: guide
module: data-engineering
section: data-engineering
title: "Change Data Capture"
status: in-review
source_custody: partial
current_path: data-engineering/03-CHANGE-DATA-CAPTURE.md
canonical_path: data-engineering/03-CHANGE-DATA-CAPTURE.md
backsource_ids: [proof-backfill:data-engineering:03-change-data-capture]
concepts: [change, data, capture]
root_concepts: [change, data]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 03 — Change Data Capture

## The Big Picture

```
consistent snapshot at P -> apply changes after P -> verify sink at Q
                                  |
                          checkpoint after durable apply
```

## Save state and a source position together

Change data capture, or CDC, maintains a downstream view by consuming changes from a source. Start with a consistent snapshot and record the source position that coordinates it with the stream. Debezium’s PostgreSQL connector, for example, records a log position during its initial snapshot and continues streaming from the coordinated position. Its row-level changes carry source position information. Separate a checkpoint used for resuming consumption from an event identity or ordering key used to apply a change safely. [@expDebezium, How the PostgreSQL connector works]

## Worked example — Maintain a current-state table

The fictional source snapshot contains A = 12 and B = 8. Use event sequence numbers with one total order for this example. The destination records each key’s latest applied sequence, including for deletions.

| Step | Event | Result |
| --- | --- | --- |
| Snapshot at 10 | A = 12, B = 8 | Two keys, total 20 |
| 11 | Update A to 17 | Two keys, total 25 |
| 12 | Insert C = 5 | Three keys, total 30 |
| 13 | Delete B | A and C, total 22 |
| Retry 12 after 13 | Insert C = 5 again | Two keys, total 22 |
| Stale write for B at 10 | Attempt to restore the old B = 8 | B stays deleted, total 22 |

In this example, apply a change only if its sequence is newer than the last sequence for that key. Store the new value or deletion and its sequence together. Save the consumption checkpoint only after the associated changes are durable. A crash between apply and checkpoint can cause replay, which the sequence checks handle. Keep B’s deletion sequence while stale writes can still arrive. In a real stream, check the event identity or order provided by the connector and transport before choosing this rule. Transaction and partition boundaries can affect that order. [@expDebezium, Change event source metadata and Delete events]

## Reconcile against a shared point

Check the expected key set, selected row values, and aggregates against a source snapshot at the same logical point. A sum can match when individual keys differ. If the required source positions have expired, recover with a new coordinated snapshot and validate the downstream state before switching readers.

## Common Confusion Points

**A delete event and a log-compaction tombstone serve different purposes.** In Debezium’s PostgreSQL connector, a delete carries change information, while a subsequent null-valued tombstone can support Kafka log compaction. The sink’s deletion behavior must follow its documented event contract. [@expDebezium, Tombstone events]

## Decision Cheat Sheet

| Question | First check |
| --- | --- |
| Where do streaming changes begin? | Boundary coordinated with the initial snapshot |
| Can replay overwrite a newer value? | Stable event identity, per-key version, and delete handling |
| Do source and sink agree? | Same logical point, key set, values, and aggregates |
