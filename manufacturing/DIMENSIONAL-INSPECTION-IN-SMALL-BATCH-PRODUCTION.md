# Dimensional Inspection in Small-Batch Production

Dimensional inspection compares a measured feature with the limits specified for the part. A drawing can set a maximum diameter, while the inspection procedure defines the instrument, measurement location, and decision rule. The drawing’s tolerance describes the product requirement. Measurement uncertainty describes the quality of the evidence available for deciding whether the requirement is met. [@r40JcgmConformity, sections 7–8]

## A result near the limit

Suppose a part has an upper tolerance limit of 10.00 mm and the documented decision rule places an acceptance limit 0.02 mm inside it. The acceptance limit is 9.98 mm. A reading of 9.99 mm falls below the tolerance limit but above the acceptance limit, so it is outside the acceptance region under that rule. The 0.02 mm interval is a guard band. Its width is a choice for this example, and a production rule should account for the uncertainty and consequences of an incorrect decision. [@r40JcgmConformity, §8.3.2]

In a small batch, recording the measured value, part identifier, instrument, and decision makes a borderline result reviewable. It also keeps an acceptance decision distinct from the numerical measurement that led to it. [@r40JcgmConformity, sections 7–8]

## See also

- [Manufacturing](00-OVERVIEW.md)

See also [Cutting Tool Wear and Surface Finish](CUTTING-TOOL-WEAR-AND-SURFACE-FINISH.md).

## What crossed between design systems

- [Three centers for a single manufactured part](THREE-CENTERS-FOR-A-SINGLE-MANUFACTURED-PART.md) · Why might a transferred design have several centroid values before any comparison with the original?
