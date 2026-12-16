---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 02-DATASET-HANDOFF.md or promote .proof/backfill/sources/data-engineering/proof-source/02-DATASET-HANDOFF.source.md after review"
proof_original: "02-DATASET-HANDOFF.md"
proof_repair_command: "proof backfill 02-DATASET-HANDOFF.md --output-source .proof/backfill/sources/data-engineering/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: "maxim.frontmatter.v1"
id: maxim:data-engineering:dataset-handoff
kind: "guide"
module: "data-engineering"
section: "data-engineering"
title: "Dataset Documentation and Handoff"
status: "in-review"
source_custody: "partial"
current_path: "data-engineering/02-DATASET-HANDOFF.md"
canonical_path: "data-engineering/02-DATASET-HANDOFF.md"
backsource_ids: [proof-backfill:data-engineering:02-dataset-handoff]
concepts: ["dataset-documentation", "lineage", "fitness-for-use"]
root_concepts: ["dataset-documentation", "lineage", "fitness-for-use"]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 02 — Dataset Documentation and Handoff

## The Big Picture

```
Collection -> snapshot -> documentation -> intended decision
                  |             |                 |
               version      gaps and rights   fitness check
                  +-------------+-----------------+
                                |
                         accept / limit / reject
```

**Reader question.** How does a receiving team decide whether a dataset
collected for one purpose can support a different task?

A datasheet gives consumers context about a dataset's motivation,
composition, collection, recommended uses, and upkeep.
[@gebruDatasheet, Proposed questions] Pair it with the exact snapshot
or release it describes. For the surrounding lifecycle, see the
[pipeline overview](00-OVERVIEW.md) and
[data governance walkthrough](../docs/data-governance-walkthrough.md).

## Describe the rows and the missing population

Record the unit of observation, the population the producer meant to
capture, the collection window, missing channels, and who can answer
questions. Document transformations and label timing. Record approval
and access restrictions alongside the version. A reproducible query
answers how you got the rows. A handoff also answers who is absent.

## Worked example: training completion exports

A training team exports 1,000 completion rows for one quarter. The
export contains web completions only. Of those rows, 920 have a course
identifier linked to the current catalog. The 80 unmatched rows are
mainly from courses that were renamed. Enrollment and offline
completion records live elsewhere.

| Incoming request | Handoff decision |
| --- | --- |
| Count web completions across all courses | Use the 1,000 rows after checking report grain and duplicates |
| Rank courses using matched rows | Show 80 unmatched rows and investigate whether exclusions change the ranking |
| Estimate the completion rate for all learners | Request enrollment records and offline completions for the same population and period |

Include the snapshot ID, extraction query, catalog version, unmatched
count, known channel exclusions, and responsible owner. Give a second
reader enough information to compute `80 / 1,000 = 8%` and explain
why that measures missing catalog matches, rather than missing learners.

## Common Confusion Points

**A dataset can be valid for its original task and unsuitable for
reuse.** Completion events alone cannot supply an enrollment denominator.
A valid snapshot can still lack the field or population required for
the proposed decision.

## Decision Cheat Sheet

| Concern | Handoff evidence |
| --- | --- |
| Need to reproduce a number | Snapshot, extraction query, transform version |
| Need to reuse for a new population | Collection scope and coverage by group |
| Need to compare versions | Change log and matching key |
| Access or reuse is uncertain | Ask the accountable owner and record the decision |
