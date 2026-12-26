---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 11-CAUSE-OF-DEATH-CERTIFICATION.md or promote .proof/backfill/sources/demography/proof-source/11-CAUSE-OF-DEATH-CERTIFICATION.source.md after review"
proof_original: "11-CAUSE-OF-DEATH-CERTIFICATION.md"
proof_repair_command: "proof backfill 11-CAUSE-OF-DEATH-CERTIFICATION.md --output-source .proof/backfill/sources/demography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:demography:cause-of-death-certification
kind: guide
module: demography
section: demography
title: "Cause-of-Death Certification as a Statistical System"
status: in-review
source_custody: partial
current_path: demography/11-CAUSE-OF-DEATH-CERTIFICATION.md
canonical_path: demography/11-CAUSE-OF-DEATH-CERTIFICATION.md
backsource_ids: [proof-backfill:demography:11-cause-of-death-certification, git-history:demography:11-cause-of-death-certification]
concepts: [cause, of, death, certification]
root_concepts: [cause, of]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 11 — Cause-of-Death Certification as a Statistical System

## The Big Picture

```
death -> medical certificate -> coded causes
                                     |
                                selection rules
                                     |
                               mortality tables
```

Cause-of-death statistics start with a certifier’s account of the sequence leading to a death. Coders translate the reported conditions into the International Classification of Diseases (ICD). Selection rules then identify an underlying cause for routine tables that assign each death to one cause. Records can also retain other conditions for analyses of multiple causes. [@r3WhoCauseOfDeath] [@r3IcdMortalityGuide, section 2.15]

| Certificate or output | What it captures |
| --- | --- |
| Part I | The causal sequence from immediate cause back to its initiating condition |
| Part II | Other significant contributing conditions outside that sequence |
| Underlying-cause table | One selected cause per death |
| Multiple-cause analysis | Conditions mentioned anywhere on the certificate |

## One death, several conditions

In an illustrative certificate, a certifier records pneumonia as the immediate cause, resulting from impaired swallowing following a stroke. A separate chronic condition that contributed to the death can be reported in Part II. The underlying cause is selected from the certified information using ICD rules. In this simplified sequence, the stroke is the initiating condition. A table grouped by underlying cause therefore represents this death differently from an analysis that counts every mention of pneumonia. [@r3IcdMortalityGuide, sections 2.15 and 3.14] [@r3CdcMortalityCoding]

## Comparing mortality series

A cause-specific count depends on which deaths were registered, how many had usable medical certification, and the rules used to turn the text into codes. A shift in who certifies deaths or a change of ICD revision can alter the distribution of reported causes. Before attributing a discontinuity to disease incidence, check the series documentation for changes in registration coverage, certificates, and classification. [@r3WhoCauseOfDeath] [@r3CdcMortalityCoding]

## Related entries

- [Vital Registration and Completeness Assessment](10-VITAL-REGISTRATION-COMPLETENESS.md) explains how the coverage of a death register is estimated.
- [Mortality and Life Expectancy](03-MORTALITY-LIFE-EXPECTANCY.md) puts cause-specific statistics in the wider study of mortality.

## Reading mortality reports

- [A break in a cause-of-death series](../public-health/A-BREAK-IN-A-CAUSE-OF-DEATH-SERIES.md) · How can a change in classification shift a mortality curve in a single year?
