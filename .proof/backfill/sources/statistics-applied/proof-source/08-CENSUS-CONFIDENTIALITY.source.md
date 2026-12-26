---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 08-CENSUS-CONFIDENTIALITY.md or promote .proof/backfill/sources/statistics-applied/proof-source/08-CENSUS-CONFIDENTIALITY.source.md after review"
proof_original: "08-CENSUS-CONFIDENTIALITY.md"
proof_repair_command: "proof backfill 08-CENSUS-CONFIDENTIALITY.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:census-confidentiality
kind: guide
module: statistics-applied
section: statistics-applied
title: "Censuses and Statistical Confidentiality"
status: in-review
source_custody: partial
current_path: statistics-applied/08-CENSUS-CONFIDENTIALITY.md
canonical_path: statistics-applied/08-CENSUS-CONFIDENTIALITY.md
backsource_ids: [proof-backfill:statistics-applied:08-census-confidentiality, git-history:statistics-applied:08-census-confidentiality]
concepts: [census, confidentiality]
root_concepts: [census, confidentiality]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 08 — Censuses and Statistical Confidentiality

## The Big Picture

```
Confidential responses -> tabulation and disclosure controls -> public statistics with release notes
```

## Protect respondents while releasing usable statistics

Statistical confidentiality concerns protection of information supplied about individual people or households. Census agencies may use several methods when preparing public releases, such as combining categories, suppressing cells, or altering public tabulations under a disclosure avoidance system. An agency has to explain how the method affects interpretation and which data products it applies to. The United Nations places confidentiality among the Fundamental Principles of Official Statistics. [@b6UNPrinciples] [@b6UNCensus] [@b6CensusDisclosure]

| Publication choice | What to ask as a data user |
| --- | --- |
| Category aggregation | Which categories were grouped for the published table? |
| Cell suppression | Does the notation stand for a withheld count, a missing value, or a different condition? |
| Controlled modification | Which estimates or tabulations were modified, and what uncertainty follows? |
| Different products | Are the table, file, and geography drawn from the same release and confidentiality system? |

## Worked example — A suppressed small-area count

An agency publishes a table for a small district with some cells marked by a disclosure symbol. A reader wants to compare the prevalence of a household characteristic between two districts. First check the legend. A withheld cell cannot be interpreted as a zero, and one district may have more usable detail than the other. Try a broader geographic level or grouping if the agency makes a comparable release available. Report the aggregation used so a reader can reproduce the comparison. [@b6UNCensus] [@b6CensusDisclosure]

## Common confusion

**Confidentiality and coverage.** Coverage asks who was counted. Confidentiality affects how their information can appear in public products. A small-area difference can reflect publication procedures as well as population or enumeration, so use the notes for the specific table. [@b6UNCensus] [@b6CensusDisclosure]

See also [census fieldwork](07-CENSUS-FIELDWORK.md).

## Decision Cheat Sheet

- Read the legend and disclosure notes before using small counts.
- Confirm that both sides of a comparison use the same geographic and product specifications.
- State any aggregation or other change you made to interpret the data.

## Related articles

- [Reading perturbed small-area census counts](READING-PERTURBED-SMALL-AREA-CENSUS-COUNTS.md)
