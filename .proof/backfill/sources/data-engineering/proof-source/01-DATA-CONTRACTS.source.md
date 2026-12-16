---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 01-DATA-CONTRACTS.md or promote .proof/backfill/sources/data-engineering/proof-source/01-DATA-CONTRACTS.source.md after review"
proof_original: "01-DATA-CONTRACTS.md"
proof_repair_command: "proof backfill 01-DATA-CONTRACTS.md --output-source .proof/backfill/sources/data-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: "maxim.frontmatter.v1"
id: maxim:data-engineering:data-contracts
kind: "guide"
module: "data-engineering"
section: "data-engineering"
title: "Data Contracts and Schema Changes"
status: "in-review"
source_custody: "partial"
current_path: "data-engineering/01-DATA-CONTRACTS.md"
canonical_path: "data-engineering/01-DATA-CONTRACTS.md"
backsource_ids: [proof-backfill:data-engineering:01-data-contracts]
concepts: ["data-contracts", "schema-evolution", "compatibility"]
root_concepts: ["data-contracts", "schema-evolution", "compatibility"]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 01 — Data Contracts and Schema Changes

## The Big Picture

```
Producer -> writer schema -> retained records -> reader schema -> consumer
    |              |                                    |          |
   owner      types and units                     compatibility  purpose
    +---------------------- versioned contract -------------------+
```

**Reader question.** How do producers change an event without breaking
a dashboard that still reads old and new records?

A contract records the owner, grain, key, field meanings, units,
null handling, and supported reader versions. A schema can express
types and defaults. Document semantics separately where the format
cannot enforce them. Start with the [pipeline overview](00-OVERVIEW.md).

## Compare both compatibility directions

In Avro, a reader can ignore writer fields it does not use. When a
reader expects a field missing from the writer schema, it uses the
reader default if one exists. Resolution fails if there is no default.
A default used during reading does not make that field optional when
writing a record with the new writer schema. Test your actual runtime
against retained writer schemas. [@avroSchemaResolution, Schema Resolution]

| Test | Question |
| --- | --- |
| New reader, old writer | Can upgraded consumers replay data already stored? |
| Old reader, new writer | Can lagging consumers read records created after the rollout? |
| Same types, new meaning | Do calculations still interpret the value the same way? |

## Worked example: add a delivery channel

The existing event records `event_id` and `amount_cents`. Add a
`channel` string with reader default `"unknown"`. The new reader
can replay old records as unknown, while the old reader can ignore
the new field. New writers provide an explicit value. A report that
groups historical events must show unknown as its own bucket.

Check one old event for 1250 cents and one new web event for 750
cents. The overall total is 2000 cents; unknown has 1250 and web has
750. If the replay totals agree but unknown disappears from the
breakdown, the report's semantic contract failed.

Deploy readers first, then enable new writes. If the producer
rolls back, keep the upgraded reader able to replay both versions.
Retire the old format only after checking the retention window and
every consumer that can still read it.

## Common Confusion Points

**A compatible type can hide a breaking change.** Reinterpreting
`amount_cents` as whole dollars can pass an integer schema check.
Introduce a separately named field, specify conversion and rounding,
and compare the totals at the consumer.

## Decision Cheat Sheet

| Proposed change | First check |
| --- | --- |
| Add a field with a default | Replay old records using the new reader |
| Change units | Use a distinct field and compare consumer calculations |
| Remove a field | Inventory readers and test the last supported old reader |
| Retire an old schema | Check retained snapshots, retries, and backfill requirements |
