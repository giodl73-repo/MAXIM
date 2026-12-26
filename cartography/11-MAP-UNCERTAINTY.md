---
maxim_schema: "maxim.frontmatter.v1"
id: maxim:cartography:map-uncertainty
kind: "guide"
module: "cartography"
section: "cartography"
title: "Showing Uncertainty on Maps"
status: "in-review"
source_custody: "partial"
current_path: "cartography/11-MAP-UNCERTAINTY.md"
canonical_path: "cartography/11-MAP-UNCERTAINTY.md"
backsource_ids: [proof-backfill:cartography:11-map-uncertainty, git-history:cartography:11-map-uncertainty]
concepts: ["thematic-maps", "uncertainty", "missing-data"]
root_concepts: ["thematic-maps", "uncertainty", "missing-data"]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 11 — Showing Uncertainty on Maps

Continue with [Survey Sampling and Nonresponse](../statistics-applied/06-SURVEY-SAMPLING.md) for a worked example.

## The Big Picture

```
Observation -> estimate -> interval -> comparison -> map decision
                   |             |                       |
                 value        precision             reader task
                   +-------------+-----------------------+
                                 |
                      distinct no-data symbol
```

**Reader question.** How can a map distinguish a low estimate from an
imprecise estimate or the absence of an estimate?

Start with [thematic maps](06-THEMATIC-MAPS.md) for value encoding and
[cartographic design](10-CARTOGRAPHIC-DESIGN.md) for visual hierarchy.
This guide considers estimates with published margins of error (MOEs)
under consistent definitions and units. The U.S. Census Bureau advises
using the MOE when comparing American Community Survey estimates.
Use the survey's prescribed comparison method for a claim about
significant differences. [@censusCompareMOE]

## Match the display to the question

If readers need the value and precision across a whole region, use
two aligned maps: one for estimates and one for MOEs. Preserve the
same boundaries, scale, and identifiers in both. If readers need to
decide whether a few named areas clear a threshold, add a small table
or interval chart. Reserve a distinct symbol for no published estimate;
a blank value should never share the same encoding as zero.

## Worked example: interpreting a threshold

Suppose a local survey estimates the percentage of households with
a particular service. The map accompanies a screening threshold of
15%. Use the reported intervals as a screening device, not as a
significance test between districts.

| District | Estimate and MOE | Interval | How to describe it |
| --- | --- | --- | --- |
| A | 12% ± 2 percentage points | 10–14% | Entire interval below the threshold |
| B | 12% ± 8 percentage points | 4–20% | Interval crosses the threshold |
| C | No published estimate | None | Show the no-estimate symbol |

A and B should have the same color in the estimate panel. Their
precision panel or annotations should differ. C uses a separate
legend entry in both panels. A reader should be able to explain
why a next step for B could be gathering better data while C first
requires checking why an estimate was unavailable.

## Common Confusion Points

**MOE uses the estimate's units.** An MOE of 8 percentage points
around 12% yields 4–20%. Readers need the confidence level and source
method alongside the map. A threshold crossing by the interval does
not establish that two different districts are statistically distinct.

## Decision Cheat Sheet

| Reader needs to know | Show |
| --- | --- |
| Where estimated values are high or low | Estimate map with consistent bins |
| Which estimates are imprecise | Aligned MOE map or interval chart |
| Which values are unavailable | Distinct missing-data symbol and reason where known |
| Whether two areas differ | Results of the survey's appropriate comparison method |

See also [The Epistemology of Maps](../philosophy/74-EPISTEMOLOGY-OF-MAPS.md).

## Standards people can share

- [Two definitions of a foot in the same map archive](../history-of-science/TWO-DEFINITIONS-OF-A-FOOT-IN-THE-SAME-MAP-ARCHIVE.md) · Why do two maps using a unit called a foot need a date and a definition?

## Following the clues on a map

- [Four years in the margin of a topographic sheet](FOUR-YEARS-IN-THE-MARGIN-OF-A-TOPOGRAPHIC-SHEET.md) · What could distinguish two maps bearing the same year in their lower right corners?

## Joan of Arc’s journeys in the trial record

- [The road cut behind Joan at Compiègne](../military-history/THE-ROAD-CUT-BEHIND-JOAN-AT-COMPIEGNE.md) · Where did Joan place herself when the sortie from Compiègne turned into a retreat?

## The first day in Normandy

- [The gap between infantry and traffic at Omaha Beach](../military-history/THE-GAP-BETWEEN-INFANTRY-AND-TRAFFIC-AT-OMAHA-BEACH.md) · Why could soldiers get inland while vehicles still struggled to leave Omaha Beach?
