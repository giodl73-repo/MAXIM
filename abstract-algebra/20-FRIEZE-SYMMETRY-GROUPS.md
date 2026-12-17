# Symmetry Groups of Frieze Patterns

A frieze pattern repeats along one direction in the plane, such as an idealized border stretching indefinitely to the left and right. Its symmetry group is the collection of rigid motions that carry the entire pattern onto itself, with composition as the group operation. The translations are integer multiples of a shortest repeat. Reflections, glide reflections, and half-turns can supply additional symmetries. There are seven possible types, distinguished by which motions the pattern admits together. [@r40FriezePlane] [@r40FriezeBurn, Frieze patterns]

## A glide applied twice

Let the strip run horizontally with centerline $y=0$. A glide that reflects across that centerline and moves one unit to the right sends $(x,y)$ to $(x+1,-y)$. Applying the same motion again sends $(x+1,-y)$ to $(x+2,y)$. The two reflections cancel and the two shifts add. A pattern formed by repeating a motif with this glide thus has a two-unit translation, even when the one-unit shift alone would send an upper motif to a position occupied by a lower motif. [@r40FriezePlane, frieze groups]

| Motion | Effect on a point |
| --- | --- |
| Glide once | $(x,y)$ goes to $(x+1,-y)$ |
| Glide twice | $(x,y)$ goes to $(x+2,y)$ |
| Inverse glide | $(x,y)$ goes to $(x-1,-y)$ |

The equation illustrates why the available operations cannot be chosen independently. Once a glide belongs to the symmetry group, its square and inverse belong as well. To classify a border, apply candidate motions to the entire repeating pattern and check if each motion preserves the placement and orientation of every motif. [@r40FriezePlane] [@r40FriezeBurn, Frieze patterns]

## See also

- [Abstract Algebra](00-OVERVIEW.md)
