---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 38-URBAN-HEAT-NEIGHBORHOODS.md or promote .proof/backfill/sources/historical-geography/proof-source/38-URBAN-HEAT-NEIGHBORHOODS.source.md after review"
proof_original: "38-URBAN-HEAT-NEIGHBORHOODS.md"
proof_repair_command: "proof backfill 38-URBAN-HEAT-NEIGHBORHOODS.md --output-source .proof/backfill/sources/historical-geography/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:historical-geography:urban-heat-neighborhoods
kind: guide
module: historical-geography
section: historical-geography
title: "Urban Heat and Neighborhood Geography"
status: in-review
source_custody: partial
current_path: historical-geography/38-URBAN-HEAT-NEIGHBORHOODS.md
canonical_path: historical-geography/38-URBAN-HEAT-NEIGHBORHOODS.md
backsource_ids: [proof-backfill:historical-geography:38-urban-heat-neighborhoods, git-history:historical-geography:38-urban-heat-neighborhoods]
concepts: [urban, heat, neighborhoods]
root_concepts: [urban, heat]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 38 — Urban Heat and Neighborhood Geography

## The Big Picture

```
Sun and weather -> surface temperatures -> air and shade conditions -> human exposure
```

## Heat changes across a city and across a day

Buildings, paving, vegetation, and local weather influence heat at neighborhood scale. A thermal image records surface temperatures. A shielded sensor records air temperature at a particular height and location. A person's exposure also depends on shade, radiant heat, activity, and time spent outdoors. The EPA distinguishes surface and atmospheric heat islands and describes methods for measuring each. [@b7EPAHeat]

| Source | What it measures | What to record |
| --- | --- | --- |
| Satellite thermal image | Temperature of visible surfaces in a particular overpass | Time, cloud conditions, and pixel size |
| Fixed air sensor | Air temperature near one location | Height, shielding, and setting |
| Mobile sensor survey | Differences along a measured route | Time of traversal, equipment, and route coverage |
| Land cover and street map | Features that may influence measured temperatures | Canopy, building form, paving, and land-use period |

## Worked example — Compare a shaded street and a parking lot

On an afternoon surface map, an exposed parking lot may be much hotter than a tree canopy. To compare the air experienced at pedestrian height, take comparable shielded measurements along both locations, record the times, and look at shade and wind. A second comparison after sunset may reveal a different spatial pattern. When using neighborhood maps tied to historical housing policy, check the date of the policy map and compare the present physical conditions before attributing heat differences to a single cause. [@b7EPAHeat] [@b7HeatHistory]

## Common confusion

**Hot surface and hot air.** A thermal image is evidence about surfaces, with its own time and resolution. Match the measurement to the question before describing how hot a street felt or how long residents were exposed. [@b7EPAHeat]

See also [the rural–urban fringe](32-RURAL-URBAN-FRINGE.md) for a comparison of measurement layers at a different urban scale.

## Decision Cheat Sheet

- Identify the temperature measure, time, and spatial resolution.
- Compare locations using compatible measurements and weather conditions.
- Add shade, activity, and duration when interpreting exposure.
