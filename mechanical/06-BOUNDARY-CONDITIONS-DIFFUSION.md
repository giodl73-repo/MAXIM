---
maxim_schema: maxim.frontmatter.v1
id: maxim:mechanical:boundary-conditions-diffusion
kind: guide
module: mechanical
section: mechanical
title: "Boundary Conditions in Diffusion Models"
status: in-review
source_custody: partial
current_path: mechanical/06-BOUNDARY-CONDITIONS-DIFFUSION.md
canonical_path: mechanical/06-BOUNDARY-CONDITIONS-DIFFUSION.md
---
# 06 — Boundary Conditions in Diffusion Models

A diffusion equation describes how a quantity spreads inside a region. A boundary condition specifies how the region interacts with its surroundings. In a rod, fixed end temperatures model contact with reservoirs that can supply or remove heat. Insulated ends have zero heat flux. The interior equation can be identical in both cases while the total heat and the long-term temperature differ. [@r35HeatNeumann]

## Two end conditions

For one-dimensional heat conduction with constant diffusivity α on the interval from 0 to L, temperature u satisfies uₜ = αuₓₓ. A Dirichlet condition specifies u at each end. A homogeneous Neumann condition specifies uₓ = 0 there. With finite, nonzero conductivity, the latter sets conductive flux to zero at both ends. [@r35HeatNeumann]

## Worked comparison

Let k = π/L and take a reference temperature T₀ and an amplitude A. For insulated ends, use u = T₀ + A exp(−αk²t) cos(kx). Its time derivative and α times its second spatial derivative both equal −αk² times the decaying term. The first spatial derivative is proportional to sin(kx), which vanishes at x = 0 and x = L. The cosine contribution integrates to zero across the interval, so the spatial mean stays at T₀. [@r35HeatNeumann]

For both ends held at T₀, replace the cosine by sin(kx). This gives a second solution with a different initial profile. The sine term vanishes at the ends, so the end temperatures stay fixed. Its spatial mean is T₀ + (2A/π) exp(−αk²t). If A is positive, that mean falls as the rod loses heat through the ends. Both examples use the same equation and decay factor. The boundary condition determines which profiles satisfy the model and whether the rod exchanges heat with its surroundings. [@r35HeatNeumann]

See also [heat transfer](03-HEAT-TRANSFER.md).
