---
maxim_schema: maxim.frontmatter.v1
id: maxim:physics:dimensionless-groups
kind: guide
module: physics
section: physics
title: "Dimensional Analysis and Nondimensional Groups"
status: in-review
source_custody: partial
current_path: physics/11-DIMENSIONLESS-GROUPS.md
canonical_path: physics/11-DIMENSIONLESS-GROUPS.md
---
# 11 — Dimensional Analysis and Nondimensional Groups

Dimensional analysis uses the dimensions of quantities to constrain the form of a relationship. The period of a simple pendulum has dimensions of time, its length has dimensions of length, and gravitational acceleration has dimensions of length divided by time squared. Combining the quantities to cancel every unit identifies which ratios can be compared directly across experiments. [@r35DimGroups]

## A pendulum example

Call the period T, the length L, and the gravitational acceleration g. The combination T√(g/L) is dimensionless. If the only other variable allowed by the model is the release angle, also dimensionless when expressed in radians, then the period can be represented as √(L/g) times a function of that angle. Matching dimensions gives the scale factor and leaves the function’s numerical value to theory or experiment. A small-angle treatment of the pendulum supplies the additional result that the dimensionless period approaches 2π. [@r35DimGroups] [@r35DimLeipzig]

## Choosing variables before forming groups

The Buckingham π theorem relates the number of independent dimensionless groups to the number of quantities and the rank of their dimensions. The analysis begins with a physical judgment about what variables matter. For example, if air resistance materially affects an experiment, a model containing only L, g, and the angle has already excluded it. Dimensional consistency checks the proposed relationship within the stated model. Agreement with measurements tests whether the model is sufficient for the case at hand. [@r35DimGroups]

See also [boundary conditions in diffusion models](../mechanical/06-BOUNDARY-CONDITIONS-DIFFUSION.md).

See also [Temperature Scales and Fixed Points](TEMPERATURE-SCALES-AND-FIXED-POINTS.md).
