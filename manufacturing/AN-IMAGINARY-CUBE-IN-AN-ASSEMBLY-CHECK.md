# An imaginary cube in an assembly check

A designer weighing two parts would put most of the weight on a heavy base. An assembly report labels a point midway between two reference locations as a centroid. Reading it as the balance point of the machine could be seriously misleading.

## Give each placement one vote

One AP242 convention assigns each direct component an imaginary cube of equal volume. Its center has coordinates of ten on all three local axes. The cubes exist for calculation and need no corresponding parts in the file. [@r100b3g034s1, section 13.1.2, page 153]

Suppose the two centers have horizontal coordinates of twenty and eighty in the parent’s frame. Their mean is fifty. Changing the actual cover from steel to plastic leaves the calculation alone.

The property helps compare positions and orientations between exchanged assemblies. [@r100b3g034s1, sections 13.1 and 13.1.2, figure 48] Check that the report says notional solids before trying to reconcile this number with physical mass.

## See also

- [CNC Machining and CAM Programming](03-CNC-CAM.md)
- [Three centers for a single manufactured part](THREE-CENTERS-FOR-A-SINGLE-MANUFACTURED-PART.md) · Why might a transferred design have several centroid values before any comparison with the original?
