---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 09-DISABILITY-LABOR-FORCE-MEASUREMENT.md or promote .proof/backfill/sources/statistics-applied/proof-source/09-DISABILITY-LABOR-FORCE-MEASUREMENT.source.md after review"
proof_original: "09-DISABILITY-LABOR-FORCE-MEASUREMENT.md"
proof_repair_command: "proof backfill 09-DISABILITY-LABOR-FORCE-MEASUREMENT.md --output-source .proof/backfill/sources/statistics-applied/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:statistics-applied:disability-labor-force-measurement
kind: guide
module: statistics-applied
section: statistics-applied
title: "Disability and Labor-Force Measurement"
status: in-review
source_custody: partial
current_path: statistics-applied/09-DISABILITY-LABOR-FORCE-MEASUREMENT.md
canonical_path: statistics-applied/09-DISABILITY-LABOR-FORCE-MEASUREMENT.md
backsource_ids: [proof-backfill:statistics-applied:09-disability-labor-force-measurement, git-history:statistics-applied:09-disability-labor-force-measurement]
concepts: [disability, labor, force, measurement]
root_concepts: [disability, labor]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 09 — Disability and Labor-Force Measurement

## The Big Picture

```
Questions about functioning + employment status rules -> group estimates with explicit denominators
```

## A survey defines both disability status and labor-force status

Population surveys can measure disability through questions about functioning. The Washington Group Short Set covers six functioning domains and includes response levels. The U.S. Current Population Survey uses its own six disability questions and publishes labor-force statistics for people with and without disabilities under that survey's definitions. A comparison needs the actual wording, threshold, population scope, and denominator for each estimate. [@b7WGShort] [@b7BLSDisability]

| Measure | Numerator | Denominator |
| --- | --- | --- |
| Employment-to-population ratio | Employed people | Population in scope |
| Labor-force participation rate | Employed plus unemployed people | Population in scope |
| Unemployment rate | People classified as unemployed | Employed plus unemployed people |

Apply each denominator within the specified disability-status group and age range. A measure of participation can differ because people are employed, are seeking work, or are outside the labor force, and only the first two groups enter the unemployment-rate denominator. [@b7BLSDisability]

## Worked example — Compare two rates

In an illustrative group of 100 people, 50 are employed, five are unemployed under the survey definition, and 45 are outside the labor force. The employment-to-population ratio is 50%, participation is 55%, and unemployment is about 9.1%. If a second group has different ages or was measured with different disability criteria, these percentages remain arithmetically correct while their substantive comparability changes. Document the survey scope and check age-specific estimates where possible. [@b7BLSDisability] [@b7WGShort]

## Common confusion

**An estimate and a clinical count.** A published estimate uses a particular set of survey questions and a population definition. Some people outside the survey's definition or coverage may face labor-market barriers. Read the measure according to the instrument that produced it. [@b7WGShort] [@b7BLSDisability]

See also [survey sampling](06-SURVEY-SAMPLING.md).

## Decision Cheat Sheet

- Locate exact question wording, response threshold, and coverage.
- Check the employment and labor-force denominators.
- Compare compatible age groups, periods, and survey designs.

See also [Functional-Difficulty Thresholds in Population Surveys](20-DISABILITY-SURVEY-THRESHOLDS.md).
