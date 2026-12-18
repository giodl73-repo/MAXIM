# Mathematical induction

**Mathematical induction** establishes a statement P(n) for every integer n ≥ 1 by proving P(1) and showing that for every integer k ≥ 1, P(k) implies P(k + 1). The first proof establishes a starting point. The second carries the property from each integer to its successor. [@openmath-induction-wave2]

## A sum formula

Let P(n) say that 1 + 2 + ⋯ + n = n(n + 1)/2. At n = 1 both sides equal 1. Let k be an arbitrary positive integer and suppose P(k) holds. Then:

`1 + 2 + ⋯ + k + (k + 1) = k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2.`

This is P(k + 1). Because k was arbitrary, the implication holds at every positive integer, so the base and step prove the formula. [@openmath-induction-wave2]

## A step without a base

Let Q(n) assert that every integer from 1 through n is at least 2. If Q(k) held, then k would be at least 2, and adding k + 1 to the range would preserve the property. The implication holds, but Q(1) fails. There is no true starting claim to carry forward. [@openmath-induction-wave2]

## See also

- [Functions and relations](25-FUNCTIONS-AND-RELATIONS.md)
