---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 11-LONGITUDINAL-SURVEYS-ATTRITION.md or promote .proof/backfill/sources/statistics-applied/proof-source/11-LONGITUDINAL-SURVEYS-ATTRITION.source.md after review"
proof_original: "11-LONGITUDINAL-SURVEYS-ATTRITION.md"
proof_repair_command: "proof backfill 11-LONGITUDINAL-SURVEYS-ATTRITION.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:longitudinal-surveys-attrition
kind: guide
module: statistics-applied
section: statistics-applied
title: "Longitudinal Surveys and Panel Attrition"
status: in-review
source_custody: partial
current_path: statistics-applied/11-LONGITUDINAL-SURVEYS-ATTRITION.md
canonical_path: statistics-applied/11-LONGITUDINAL-SURVEYS-ATTRITION.md
backsource_ids: [proof-backfill:statistics-applied:11-longitudinal-surveys-attrition, git-history:statistics-applied:11-longitudinal-surveys-attrition]
concepts: [longitudinal, surveys, attrition]
root_concepts: [longitudinal, surveys]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 11 — Longitudinal Surveys and Panel Attrition

## The Big Picture

```
Baseline sample -> repeat contact and changing circumstances -> return or attrition -> adjusted estimates
```

## Repeated measurements depend on who stays in the sample

A longitudinal survey follows people, households, or other units across waves. It can estimate transitions that repeated unrelated cross-sections cannot follow for the same participants. Attrition arises when people who were in the panel no longer provide an interview, and some participants can return after missing a wave. If remaining participants differ in ways relevant to an outcome, estimates from complete records can misrepresent change. Understanding Society documents trends in attrition and retention across its waves. [@b9Attrition] [@b9Refresh]

| Feature | What it changes |
| --- | --- |
| Unit of follow-up | Which people or households remain eligible after a move or household change |
| Intermittent missing wave | Which transitions can be observed for a returning participant |
| Longitudinal weights | How the retained sample contributes under stated adjustment assumptions |
| Refreshment sample | What new cases reveal about the later population without supplying their missing earlier observations |

## Worked example — Losing people during a transition

Suppose a survey records stable employment at its first wave and follows all respondents after a year. Participants who lose a job and move may be more difficult to contact. If those responses are missing more often, the proportion who remain employed among reinterviewed participants can appear too high. Compare retained and missing cases using baseline information, inspect the appropriate longitudinal weights, and state what remains unknown about the outcome for those who left. A later refreshment sample can help assess the later distribution under additional assumptions. [@b9Attrition] [@b9Refresh]

## Common confusion

**A smaller sample and selective loss.** Fewer observations can reduce precision. Loss associated with the outcome can also change who the observations represent. Assess those effects separately. [@b9Attrition]

See also [survey sampling](06-SURVEY-SAMPLING.md).

## Decision Cheat Sheet

- Identify who was eligible at each wave.
- Report response and return patterns across groups.
- Explain the assumptions behind weighting and any use of refreshment samples.

See also [Household Formation and Demographic Measurement](12-HOUSEHOLD-FORMATION-MEASUREMENT.md).

[School-to-Work Transition Surveys](17-SCHOOL-TO-WORK-TRANSITION-SURVEYS.md) examines how definitions and work histories shape transition rates.
