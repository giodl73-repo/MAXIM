---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 07-PSYCHOLOGICAL-MEASUREMENT.md or promote .proof/backfill/sources/psychology/proof-source/07-PSYCHOLOGICAL-MEASUREMENT.source.md after review"
proof_original: "07-PSYCHOLOGICAL-MEASUREMENT.md"
proof_repair_command: "proof backfill 07-PSYCHOLOGICAL-MEASUREMENT.md --output-source .proof/backfill/sources/psychology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:psychology:psychological-measurement
kind: guide
module: psychology
section: psychology
title: "Psychological Measurement"
status: in-review
source_custody: partial
current_path: psychology/07-PSYCHOLOGICAL-MEASUREMENT.md
canonical_path: psychology/07-PSYCHOLOGICAL-MEASUREMENT.md
backsource_ids: [proof-backfill:psychology:07-psychological-measurement, git-history:psychology:07-psychological-measurement]
concepts: [psychological, measurement]
root_concepts: [psychological, measurement]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 07 — Psychological Measurement

## The Big Picture

```
Construct -> observation -> score -> interpretation -> use
                                |                       |
                           precision             evidence for this use
```

Psychological measurement turns observed responses or behavior into scores. Start with [Education Assessment](../education/05-ASSESSMENT.md) for testing in schools. This entry asks how the same reasoning works when a team wants to measure an experience outside the classroom.

## Define the construct and the intended conclusion

A **construct** is a concept such as perceived time pressure. A **score** summarizes the responses collected under specific conditions. Specify what the score should represent, for whom, over what time period, and for which decision. The testing standards distinguish score reliability or precision from the evidence supporting a proposed interpretation and use. [@maximTestingStandards, chapters 1–2]

Reliability evidence depends on the question. Agreement between raters matters when people score observations. Stability across administrations can be informative when the construct should stay stable. A change over time can also reflect genuine variation if the score is meant to track a changing experience. [@maximApaAssessment, Guideline 6]

## Worked example — Two measures of time pressure

A fictional workplace team wants to understand **weekly perceived time pressure at the group level**. A repeated questionnaire asks about rushed work, conflicting deadlines, and time to recover between tasks. A system log counts after-hours messages.

| Measure | What it can support | What to check next |
| --- | --- | --- |
| Questionnaire | A summary of self-reported experiences in the surveyed group | Whether items cover the construct, how staff interpret them, who responds, and how much precision the group comparison needs |
| Message count | A record of logged behavior under a defined counting rule | Scheduled posts, shifts, work outside the messaging system, and whether counts relate to perceived pressure in the intended group |

A precise message count can be a poor measure of experienced pressure. Agreement with the questionnaire would be one piece of evidence. Staff could report high pressure while sending few messages because most work happens offline. The questionnaire also needs evidence about coverage and interpretation. Use the example to compare group-level measures. Individual diagnosis or employee ranking would require evidence suited to those purposes. [@maximApaAssessment, Guideline 6]

## Common Confusion Points

**A supported use has a scope.** Evidence for a group-level comparison cannot by itself support ranking individuals. Check what changes when the population, conditions, or decision changes.

## Decision Cheat Sheet

| Question | First check |
| --- | --- |
| What does this score mean? | Construct, scoring rule, population, and proposed interpretation |
| How much noise matters? | Precision for the comparison or decision being made |
| Can it support a new use? | Evidence about the new setting, population, and consequences |

See also [Eyewitness Memory](11-EYEWITNESS-MEMORY.md).

See also [Psychology of Time Perception](12-TIME-PERCEPTION.md).

See also [Psychology of Language Processing](13-PSYCHOLOGY-LANGUAGE-PROCESSING.md).

See also [Measurement Invariance Across Groups](28-MEASUREMENT-INVARIANCE-GROUPS.md).

See also [Observer Agreement in Behavioral Coding](32-OBSERVER-AGREEMENT-BEHAVIORAL-CODING.md).
