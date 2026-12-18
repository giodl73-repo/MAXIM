---
maxim_schema: maxim.frontmatter.v1
id: maxim:environmental-engineering:water-distribution-leakage
kind: guide
module: environmental-engineering
section: environmental-engineering
title: "Water Distribution Leakage and District Metering"
status: in-review
source_custody: partial
current_path: environmental-engineering/11-WATER-DISTRIBUTION-LEAKAGE.md
canonical_path: environmental-engineering/11-WATER-DISTRIBUTION-LEAKAGE.md
backsource_ids: [proof-backfill:environmental-engineering:11-water-distribution-leakage]
concepts: [water, distribution, leakage]
root_concepts: [water, distribution]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# 11 — Water Distribution Leakage and District Metering

## The Big Picture

```
Defined metered area → water balance → uncertainty and loss categories → follow-up
```

## A meter creates a comparison across a boundary

A district metered area is a defined part of a water distribution network in which flows across its boundary can be measured or accounted for. A balance compares water entering the area, adjusted for exports and changes in storage where applicable, with authorized consumption over the same period. The remaining loss includes possible real losses, such as leakage, and apparent losses, such as meter under-registration or data errors. This distinction guides investigation. [@r3WaterAudit] [@r3WaterControl]

| Term | What to check |
| --- | --- |
| Net input | Boundaries, meter timing, exports, and measurement error |
| Authorized consumption | Billed and authorized unbilled water |
| Apparent losses | Meter or data errors and unauthorized consumption |
| Real losses | Water physically lost in the distribution system |

## Worked balance — One month, one district

Suppose an illustrative district has 10,000 cubic metres of metered input, no export, and no net change in storage. It has 8,600 cubic metres of billed consumption and 300 of estimated authorized unbilled consumption. The provisional water-loss balance is 1,100 cubic metres, or 11% of input. If the estimate of authorized unbilled consumption rises by 200, estimated losses fall to 900 cubic metres, or 9%. The calculation is sensitive to the quality of that estimate. Neither balance allocates the residual between apparent and real losses. [@r3WaterAudit] [@r3WaterControl]

## Common confusion

**Non-revenue water and leakage.** Some water that brings in no revenue is authorized use. Keep authorized unbilled use and apparent losses visible before interpreting the real-loss component. [@r3WaterAudit]

See also [Water Treatment](01-WATER-TREATMENT.md).

## Decision Cheat Sheet

- Define the area, interval, units, and storage assumptions.
- Keep authorized unbilled consumption distinct from loss.
- Assess data uncertainty before allocating losses or prioritizing inspection.

See also [Commercial losses in water utility balances](18-COMMERCIAL-LOSSES-IN-WATER-UTILITY-BALANCES.md).
