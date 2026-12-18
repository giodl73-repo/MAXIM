# Discrete probability models

A **binomial distribution** models the number of successes in a fixed number of independent trials with the same success probability. A **hypergeometric distribution** models the number of successes in a simple random sample drawn without replacement from a finite population with a fixed number of successes. Both count successes, but the sampling designs give different probabilities. [@psu-discrete-counts-wave2] [@psu-binomial-wave2]

## The same event in two samples

A box contains four red and six blue counters. Draw three counters and ask for exactly two red.

- With replacement, each draw has red probability 0.4 and the three draws are independent. The binomial probability is `3 × 0.4² × 0.6 = 0.288`.
- Without replacement, each three-counter subset is equally likely. There are `C(4,2) × C(6,1) = 36` subsets with exactly two red, out of `C(10,3) = 120`. The probability is `36 ÷ 120 = 0.300`.

Here C(n,k) counts the ways to choose k objects from n without regard to order. In the second design, drawing a red counter changes the proportion of red counters among those remaining. When the sample is very small relative to its population, that change may be small enough for a binomial approximation. [@psu-discrete-counts-wave2] [@psu-binomial-wave2]

## See also

- [Measure-Theoretic Probability Foundations](01-PROBABILITY-FOUNDATIONS.md)
- [The continuity correction](101-CONTINUITY-CORRECTION.md)
