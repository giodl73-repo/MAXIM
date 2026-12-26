---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 06-SURVEY-SAMPLING.md or promote .proof/backfill/sources/statistics-applied/proof-source/06-SURVEY-SAMPLING.source.md after review"
proof_original: "06-SURVEY-SAMPLING.md"
proof_repair_command: "proof backfill 06-SURVEY-SAMPLING.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:survey-sampling
kind: guide
module: statistics-applied
section: statistics-applied
title: "Survey Sampling and Nonresponse"
status: in-review
source_custody: partial
current_path: statistics-applied/06-SURVEY-SAMPLING.md
canonical_path: statistics-applied/06-SURVEY-SAMPLING.md
backsource_ids: [proof-backfill:statistics-applied:06-survey-sampling, git-history:statistics-applied:06-survey-sampling]
concepts: [survey, sampling]
root_concepts: [survey, sampling]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 06 — Survey Sampling and Nonresponse

## The Big Picture

```
Target population -> frame -> selected sample -> respondents -> estimate
                        |                            |
                    coverage gap                  nonresponse
```

## Define who the estimate describes

The target population is the group named in the conclusion. The sample frame is the practical list or mechanism used to reach it. In a probability design, selection probabilities are known from the design. After selection, some sampled units respond. Selection, coverage, and response can each change who contributes to the final estimate. See [Experimental Design](01-EXPERIMENTAL-DESIGN.md) for the separate question of how treatment gets assigned. [@expAapor, Designing Your Sample]

## Worked example — One town, two neighborhoods

A fictional town wants to estimate support for an evening bus among 1,000 households. North and South each contain 500 households. The organizers randomly select 100 households in each neighborhood.

| Neighborhood | Invited | Responded | Support |
| --- | ---: | ---: | ---: |
| North | 100 | 80 | 48 |
| South | 100 | 40 | 16 |
| Total | 200 | 120 | 64 |

Among respondents, support is 64/120, or **53.3%**. North’s respondents report 48/80 = **60%** support and South’s report 16/40 = **40%**. The response rates themselves are 80% and 40%, respectively. Give each neighborhood half the total weight because each contains half the town’s households. Equivalently, give each North respondent a weight of 500/80 = 6.25 and each South respondent a weight of 500/40 = 12.5. The weighted support estimate is **50%**. This adjustment assumes the respondents represent their own neighborhoods on the outcome. [@expAapor, Analyzing and Reporting] [@expAaporNonresponse, question 10]

Try a sensitivity check. Suppose 20% of South’s 60 nonrespondents among selected households support the bus. South’s full selected group would then have 16 + 12 = 28 supporters, or 28%. If North’s nonrespondents have the same 60% support as its respondents, the two-neighborhood estimate under this scenario becomes **44%**. The difference shows how a within-neighborhood response assumption can change the conclusion. [@expAaporNonresponse, questions 9–10]

## Common Confusion Points

**Sampling error and nonresponse bias need different evidence.** A margin of sampling error under a stated design does not quantify all other errors. Check the frame, questionnaire, response patterns, and adjustment before mapping estimates. See [Showing Uncertainty on Maps](../cartography/11-MAP-UNCERTAINTY.md).

## Decision Cheat Sheet

| Question | First evidence |
| --- | --- |
| Who should the estimate describe? | Target definition and frame coverage |
| Who was eligible to answer? | Selection and fieldwork records |
| Why did people receive different weights? | Design probabilities, response model, and population benchmarks |
| Would the conclusion survive different assumptions? | A documented sensitivity analysis |

See also [Census Fieldwork](07-CENSUS-FIELDWORK.md).

See also [Disability and Labor-Force Measurement](09-DISABILITY-LABOR-FORCE-MEASUREMENT.md).

See also [How Inflation Indices Are Built](10-HOW-INFLATION-INDICES-ARE-BUILT.md).

See also [Longitudinal Surveys and Panel Attrition](11-LONGITUDINAL-SURVEYS-ATTRITION.md).

## Further reading in MAXIM

- [Household Wealth Surveys and Top-Tail Coverage](13-HOUSEHOLD-WEALTH-TOP-TAIL.md)

- [Time-Use Diaries and Unpaid Work](15-TIME-USE-DIARIES-UNPAID-WORK.md)

## Related articles

- [Statistical business registers](STATISTICAL-BUSINESS-REGISTERS.md)
