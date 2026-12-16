---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 00-OVERVIEW.md or promote .proof/backfill/sources/data-engineering/proof-source/00-OVERVIEW.source.md after review"
proof_original: "00-OVERVIEW.md"
proof_repair_command: "proof backfill 00-OVERVIEW.md --output-source .proof/backfill/sources/data-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: "maxim.frontmatter.v1"
id: maxim:data-engineering:overview
kind: "guide"
module: "data-engineering"
section: "data-engineering"
title: "Data Engineering: From Events to Published Tables"
status: "in-review"
source_custody: "partial"
current_path: "data-engineering/00-OVERVIEW.md"
canonical_path: "data-engineering/00-OVERVIEW.md"
backsource_ids: [proof-backfill:data-engineering:00-overview]
concepts: ["pipelines", "event-time", "backfills"]
root_concepts: ["pipelines", "event-time", "backfills"]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 00 — Data Engineering: From Events to Published Tables

Continue with [Change Data Capture](03-CHANGE-DATA-CAPTURE.md) for a worked example.

## The Big Picture

```
Producer -> durable input -> transform -> validate -> publish
                 |                |           |         |
             replay range      run ID      checks    version
                 +----------------+-----------+---------+
                                  |
                              audit trail
```

**Reader question.** How do I build a table I can correct after late events
arrive without counting them twice or silently changing a published report?

Start with [cloud data platforms](../cloud-architecture/07-DATA-PLATFORMS.md)
for storage and compute choices. This guide assumes a durable input that
retains events for the full correction window and a stable event identifier.

## Choose the grain and clock

Write down what one input row means and what one output row means. A
checkout event can arrive more than once, while the daily output has one
row per store and business date. Use the event timestamp in the store's
reporting time zone to assign its date. Store arrival time separately so
you can tell why a report changed. Beam's windowing model distinguishes
event time, processing time, and progress estimates called watermarks.
A watermark can pass the end of a window before every event arrives.
[@beamProgrammingWindows, Watermarks and late data]

## Worked example: correct a daily total

A store's Monday table was built from events A and B, worth 12 and 8.
On Tuesday, A is redelivered and a delayed Monday event C arrives for 5.
Deduplicating by event ID gives A, B, C. Monday's revised total is 25,
up from 20. Appending both Tuesday arrivals to the old aggregate would
give 37. Assigning C to Tuesday would put the value on the wrong date.

Rebuild Monday from the retained inputs, check the unique-event count
and sum, then atomically replace that day's output where the storage
system supports it. Record the input range, transform version, old
output version, and replacement version. Replay a second time and
compare results. If input can change during the check, freeze a snapshot
or record exactly which versions the replay read.

## Common Confusion Points

**A duplicate and a correction need different handling.** Two identical
deliveries can be collapsed. Conflicting values for the same ID need an
explicit version rule or quarantine. Arbitrarily taking the last row
makes replay order affect the totals.

For interface changes, use [data contracts](01-DATA-CONTRACTS.md).
Before releasing the resulting dataset, prepare its
[handoff record](02-DATASET-HANDOFF.md).

## Decision Cheat Sheet

| Situation | Decision |
| --- | --- |
| A known delivery repeats | Deduplicate on the stable event ID |
| A late event changes an open date | Rebuild and replace the affected partition |
| A date has passed its correction window | Record the exception and follow the publication policy |
| Consumers disagree on which output is current | Inspect the published version, run ID, and input snapshot |
