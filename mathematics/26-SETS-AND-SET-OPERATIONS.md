# Sets and set operations

A set is a collection of distinct elements. Write **x ∈ A** to say that x is an element of A and **B ⊆ A** to say that every element of B belongs to A. For example, when A = {1, 2, 3}, the number 2 is an element of A and the set {2} is a subset of A. [@r42OscarSets]

## Three ways to combine sets

Let A = {1, 2, 3} and B = {2, 3, 4}.

| Operation | Meaning | Result |
| --- | --- | --- |
| Union, A ∪ B | Belongs to at least one set | {1, 2, 3, 4} |
| Intersection, A ∩ B | Belongs to both sets | {2, 3} |
| Difference, A ∖ B | Belongs to A but is absent from B | {1} |

Reversing a union or intersection gives the same result. Reversing the difference gives B ∖ A = {4}. [@r42OscarSets]

## Finding a common domain

If one vector field is defined on A and another on B, their pointwise sum is defined wherever both fields have values. For example, let A be the set of points with x > 0 and B the set of points with y > 0. The natural domain of the sum is their intersection, the first quadrant with the axes excluded. [@r42OscarSets]

## See also

- [Vector Calculus — The Language of Maxwell's Equations](01-VECTOR-CALC.md)
- [05 — Groups, Sets, and Abstract Algebra](05-GROUPS-SETS-ALGEBRA.md)

## Related methods and examples

- [Inclusion–exclusion and overlapping sets](INCLUSION-EXCLUSION-AND-OVERLAPPING-SETS.md)
- [The distinction between countable and uncountable sets](THE-DISTINCTION-BETWEEN-COUNTABLE-AND-UNCOUNTABLE-SETS.md)
- [The Cartesian product and ordered tuples](THE-CARTESIAN-PRODUCT-AND-ORDERED-TUPLES.md)
