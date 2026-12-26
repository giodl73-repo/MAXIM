---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 13-COMPARING-STORM-HYDROGRAPHS.md or promote .proof/backfill/sources/hydrology/proof-source/13-COMPARING-STORM-HYDROGRAPHS.source.md after review"
proof_original: "13-COMPARING-STORM-HYDROGRAPHS.md"
proof_repair_command: "proof backfill 13-COMPARING-STORM-HYDROGRAPHS.md --output-source .proof/backfill/sources/hydrology/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:hydrology:comparing-storm-hydrographs
kind: guide
module: hydrology
section: hydrology
title: Comparing Storm Hydrographs Across Catchments
status: source-custody
source_custody: partial
current_path: hydrology/13-COMPARING-STORM-HYDROGRAPHS.md
canonical_path: hydrology/13-COMPARING-STORM-HYDROGRAPHS.md
backsource_ids: [proof-backfill:hydrology:13-comparing-storm-hydrographs, git-history:hydrology:13-comparing-storm-hydrographs]
concepts: [comparing, storm, hydrographs]
root_concepts: [comparing, storm]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Comparing Storm Hydrographs Across Catchments

A discharge hydrograph plots the volume of water passing a stream gauge per unit time. Storm hydrographs reveal how quickly a catchment responds, how high discharge rises and how long it takes to recede. Comparing them can show that events with similar peaks delivered very different volumes of water. [@r52UsgsStreamflow]

## Choosing comparable measurements

The maximum discharge measures the peak. Integrating discharge over the comparison period gives the volume passing the gauge. Dividing that volume by the drainage area expresses it as an equivalent water depth and makes comparisons across basin sizes easier. When estimating storm runoff specifically, the analyst also needs a defensible estimate of the background flow and an event window that includes the response. [@r52UsgsStreamflow] [@r52UsgsBfChem]

## Interpreting differences in shape

A brief, sharp peak and a broad peak can reflect differences in rainfall timing, catchment storage or the movement of water through tributaries. To interpret the shapes, compare rainfall and discharge on the same time axis and check the starting flow and the distribution of rainfall over each basin. Multiple events provide a stronger basis for attributing a difference to the catchment itself. [@r52UsgsStreamflow] [@r52UsgsBfChem]

## See also

- [Precipitation and Runoff](01-PRECIPITATION-RUNOFF.md)
- [Baseflow and Dry-Season Streamflow](11-BASEFLOW-AND-DRY-SEASON-STREAMFLOW.md)

## Reading river observations

- [Why zero on a river gauge can be wet](WHY-ZERO-ON-A-RIVER-GAUGE-CAN-BE-WET.md) · What changes in a river record if the surveyor lowers the reference level by one foot?
