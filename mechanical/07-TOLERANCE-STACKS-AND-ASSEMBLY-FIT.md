---
maxim_schema: maxim.frontmatter.v1
id: maxim:mechanical:tolerance-stacks-and-assembly-fit
kind: guide
module: mechanical
section: mechanical
title: "Tolerance Stacks and Assembly Fit"
status: in-review
source_custody: partial
current_path: mechanical/07-TOLERANCE-STACKS-AND-ASSEMBLY-FIT.md
canonical_path: mechanical/07-TOLERANCE-STACKS-AND-ASSEMBLY-FIT.md
---
# 07 — Tolerance Stacks and Assembly Fit

A tolerance stack estimates how variation in individual dimensions affects a dimension that matters in an assembly. A clearance can vary because each component in the chain varies. A worst-case calculation chooses the permitted dimensions that produce the smallest or largest result for that specific clearance. [@r35ScholzTolerance, §3.1]

## Worked example

An enclosure has an internal width of 30.00 ± 0.20 mm. Two blocks fitted side by side each have a width of 14.75 ± 0.15 mm. With rigid parts aligned along one axis, and ignoring other geometric variation, clearance is enclosure width minus the two block widths.

| Case | Calculation | Clearance |
| --- | --- | ---: |
| Nominal | 30.00 − 14.75 − 14.75 | 0.50 mm |
| Minimum | 29.80 − 14.90 − 14.90 | 0.00 mm |
| Maximum | 30.20 − 14.60 − 14.60 | 1.00 mm |

The dimensions allow a nominal gap and a zero-clearance worst case. If the design requires positive clearance for insertion, the present limits do not guarantee it in this model. The equation gives each component’s sign. The smallest opening and widest blocks determine the minimum, rather than taking the smallest value for every term. [@r35ScholzTolerance, §3.1]

## When the chain needs more detail

The one-axis model leaves out position, orientation, and shape. An assembly with those sensitivities needs a chain that accounts for them. Statistical methods can estimate probable assembly outcomes given distributions and dependencies. That is a different result from a guaranteed interval using permitted ranges, and reporting which result was calculated is part of the engineering comparison. [@r35ScholzTolerance]

See also [machine design](04-MACHINE-DESIGN.md).
