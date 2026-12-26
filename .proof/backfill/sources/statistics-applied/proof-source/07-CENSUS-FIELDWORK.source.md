---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 07-CENSUS-FIELDWORK.md or promote .proof/backfill/sources/statistics-applied/proof-source/07-CENSUS-FIELDWORK.source.md after review"
proof_original: "07-CENSUS-FIELDWORK.md"
proof_repair_command: "proof backfill 07-CENSUS-FIELDWORK.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:census-fieldwork
kind: guide
module: statistics-applied
section: statistics-applied
title: "Census Fieldwork"
status: in-review
source_custody: partial
current_path: statistics-applied/07-CENSUS-FIELDWORK.md
canonical_path: statistics-applied/07-CENSUS-FIELDWORK.md
backsource_ids: [proof-backfill:statistics-applied:07-census-fieldwork, git-history:statistics-applied:07-census-fieldwork]
concepts: [census, fieldwork]
root_concepts: [census, fieldwork]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 07 — Census Fieldwork

## The Big Picture

```
Residence rules → address listing → response → follow-up → coverage evaluation
```

## An enumeration begins before an interview

A population census needs a reference date, a definition of whom to count, and an operational way to reach people within its territory. An address list can organize enumeration where it fits the local housing system. Places without standardized addresses may require mapped areas and local listing. Fieldwork connects those definitions and frames to actual people. Different census systems can combine field visits, self-response, and administrative records. [@waveUNCensus]

| Field problem | Where the error enters | What to check |
| --- | --- | --- |
| An apartment building is missing | Frame coverage | Mapping and address listing |
| A listed household never responds | Unit nonresponse | Contact history and follow-up |
| A respondent omits one resident | Within-household omission | Household roster and residence instructions |
| Someone is counted at two homes | Duplication | Reference-date residence rules and matching |

## Worked example — Zero net error

Imagine that 100 people satisfied the residence rule. Enumerators recorded 95 of them, and duplicate records added another five. The published total of 100 would match the target, while ten records would still be implicated in coverage errors: five missing people and five extra records. The errors might affect different neighborhoods or demographic groups. The U.S. Census Bureau's 2020 evaluation used a post-enumeration survey and demographic analysis, two approaches with different inputs. Its releases showed that aggregate estimates can hide subgroup differences. [@waveCensusCoverage]

## Common confusion

**Field follow-up and post-enumeration evaluation.** Follow-up tries to complete the operating census. A later coverage study estimates what the completed census missed or counted in error. Matching and measurement assumptions affect the resulting estimates. [@waveUNCensus] [@waveCensusCoverage]

See also [survey sampling and nonresponse](06-SURVEY-SAMPLING.md).

## Decision Cheat Sheet

- Ask who qualifies under the residence rule before comparing totals.
- Diagnose frame omissions separately from missing responses at known addresses.
- Check whether published coverage estimates describe net error or distinguish omissions and erroneous enumerations.

See also [Censuses and Statistical Confidentiality](08-CENSUS-CONFIDENTIALITY.md).


## Further reading in MAXIM

- [Agricultural Censuses and Holding Definitions](16-AGRICULTURAL-CENSUSES-HOLDING-DEFINITIONS.md)

See also [Post-Enumeration Surveys](POST-ENUMERATION-SURVEYS.md).

## Related articles

- [Resolving nonresponse in the 2020 U.S. census](RESOLVING-NONRESPONSE-IN-THE-2020-U-S-CENSUS.md)
