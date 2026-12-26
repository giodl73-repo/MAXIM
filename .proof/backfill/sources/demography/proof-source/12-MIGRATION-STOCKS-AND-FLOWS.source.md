---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 12-MIGRATION-STOCKS-AND-FLOWS.md or promote .proof/backfill/sources/demography/proof-source/12-MIGRATION-STOCKS-AND-FLOWS.source.md after review"
proof_original: "12-MIGRATION-STOCKS-AND-FLOWS.md"
proof_repair_command: "proof backfill 12-MIGRATION-STOCKS-AND-FLOWS.md --output-source .proof/backfill/sources/demography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:demography:migration-stocks-and-flows
kind: guide
module: demography
section: demography
title: "Migration Stocks and Flows in Official Statistics"
status: in-review
source_custody: partial
current_path: demography/12-MIGRATION-STOCKS-AND-FLOWS.md
canonical_path: demography/12-MIGRATION-STOCKS-AND-FLOWS.md
backsource_ids: [proof-backfill:demography:12-migration-stocks-and-flows, git-history:demography:12-migration-stocks-and-flows]
concepts: [migration, stocks, and, flows]
root_concepts: [migration, stocks]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 12 — Migration Stocks and Flows in Official Statistics

## The Big Picture

```
start date stock -> entries and exits -> end date stock
                    plus other changes
                    to group membership
```

A migration stock counts people who meet a definition at a particular date. An international migration flow counts people changing country of residence during an interval. Stocks and flows answer different questions and may be defined using different population criteria. Birthplace and citizenship are common criteria for stock estimates, while previous and current residence are central to measuring flows. [@r3UnMigrationMobility, glossary] [@r3UndesaMigrantStock]

| Measure | Time reference | Example |
| --- | --- | --- |
| Foreign-born stock | A specified date | Residents born abroad on census day |
| Foreign-citizen stock | A specified date | Residents who hold foreign citizenship, under the series’ citizenship rules |
| Immigration flow | A period | People who establish residence in the country during the year |
| Emigration flow | A period | People who leave the resident population to establish residence abroad |

## Why stock growth differs from immigration

Suppose a country starts a year with 100,000 foreign-born residents. During the year, 12,000 foreign-born residents arrive, 5,000 leave, and 1,000 die. If these are the only changes, the end-of-year foreign-born stock is 106,000. Immigration into that particular group was 12,000. The country’s full immigration flow could also include returning residents born in the country. If the stock is measured by citizenship, naturalization can change group membership without a move. [@r3UnMigrationMobility, glossary] [@r3UnMigrationHandbook]

## Comparing countries

Check whether the stock uses country of birth or citizenship and which reference date is used. For a flow, check the residence-duration requirement and coverage of returning citizens. A register, census, survey, or border system can observe different aspects of a move. Counts of border crossings include travel and repeated crossings, so a series based on border records needs a rule for identifying changes of residence. [@r3UnMigrationMobility] [@r3UnMigrationHandbook]

## Related entries

- [Migration](04-MIGRATION.md) introduces why people move and how migration changes populations.
- [Internal Migration and Usual Residence Rules](13-INTERNAL-MIGRATION-USUAL-RESIDENCE.md) applies residence definitions to moves within a country.

## Patterns of migration

- [A migration survey’s missing children](A-MIGRATION-SURVEYS-MISSING-CHILDREN.md) · Why might a count of people born abroad describe a very different community from one based on family migration history?

## Measuring migration

- [A county line between two tax returns](A-COUNTY-LINE-BETWEEN-TWO-TAX-RETURNS.md) · Why can one family move appear in two county tables and leave the state totals untouched?
