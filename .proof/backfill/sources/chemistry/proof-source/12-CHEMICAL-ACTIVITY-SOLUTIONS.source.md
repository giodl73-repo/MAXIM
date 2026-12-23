---
tags: [backfill]
ops: [backfill]
content_tags: [markdown]
proof_generated_status: generated_candidate
proof_safe_edit_path: "edit 12-CHEMICAL-ACTIVITY-SOLUTIONS.md or promote .proof/backfill/sources/chemistry/proof-source/12-CHEMICAL-ACTIVITY-SOLUTIONS.source.md after review"
proof_original: "12-CHEMICAL-ACTIVITY-SOLUTIONS.md"
proof_repair_command: "proof backfill 12-CHEMICAL-ACTIVITY-SOLUTIONS.md --output-source .proof/backfill/sources/chemistry/proof-source --literal-first --check-roundtrip"
---
---
maxim_schema: maxim.frontmatter.v1
id: maxim:chemistry:chemical-activity-solutions
kind: guide
module: chemistry
section: chemistry
title: Chemical Activity in Nonideal Solutions
status: source-custody
source_custody: partial
current_path: chemistry/12-CHEMICAL-ACTIVITY-SOLUTIONS.md
canonical_path: chemistry/12-CHEMICAL-ACTIVITY-SOLUTIONS.md
backsource_ids: [proof-backfill:chemistry:12-chemical-activity-solutions, git-history:chemistry:12-chemical-activity-solutions]
concepts: [chemical, activity, solutions]
root_concepts: [chemical, activity]
index_roles: [guide, root-concept]
remap_from: []
remap_to: []
updated: null
---
# Chemical Activity in Nonideal Solutions

Two solutions can have the same concentration of a solute while giving it different thermodynamic tendencies to participate in a process. Chemical activity expresses that tendency relative to a specified standard state. It enters relations for the chemical potential and for equilibrium. [@r35IUPACActivity] [@r35IUPACCoeff]

## What an activity coefficient corrects

On a mole-fraction scale, a component's activity can be written as $a_i=\gamma_i x_i$, with $x_i$ its mole fraction and $\gamma_i$ its activity coefficient in the chosen convention. When the coefficient is one, the activity on that scale equals the mole fraction. A nonideal mixture can have coefficients different from one because the surroundings of molecules change with composition. [@r35IUPACCoeff]

The numerical coefficient depends on the concentration scale and standard state. Activities and coefficients taken from different conventions need to be related before they can be used together. Stating the convention makes clear how the composition of a measured solution enters an equilibrium calculation. [@r35IUPACActivity] [@r35IUPACCoeff]

## See also

- [chemistry](00-OVERVIEW.md)

## Composition and phase equilibrium

- [Estimating an activity coefficient from vapor pressure](ESTIMATING-AN-ACTIVITY-COEFFICIENT-FROM-VAPOR-PRESSURE.md)
