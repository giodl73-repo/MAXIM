# Coupling in probability

A coupling gives two random variables a joint distribution while keeping each variable's prescribed distribution. Those individual distributions are the marginals. How the variables depend on each other can change from one coupling to another. [@r48PowellCoupling]

## Two ways to couple coin outcomes

Let X equal 1 with probability 0.3 and Y equal 1 with probability 0.6, with 0 otherwise. With independent draws, the chance they differ is 0.3 × 0.4 + 0.7 × 0.6 = 0.54. With a single uniform draw U from zero to one, set X to 1 when U is below 0.3 and Y to 1 when U is below 0.6. Each variable keeps its original probability of equaling 1. They now differ only when U falls between the thresholds, which has probability 0.30.

## Why make the outcomes agree?

For any event A, the difference between its probabilities under two models cannot exceed the probability that coupled draws disagree. On draws where X equals Y, the event either occurs for both or fails for both. This makes couplings useful for comparing distributions, including the distributions of Markov chains started from different states. [@r48PowellCoupling]

## See also

- [Probability foundations](01-PROBABILITY-FOUNDATIONS.md)
