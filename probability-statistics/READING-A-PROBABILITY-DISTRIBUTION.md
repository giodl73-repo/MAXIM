# Reading a probability distribution

A probability distribution describes how probability is assigned across the possible values of a random variable. For a discrete variable, probability mass gives the probability of one value. For a continuous variable with a density, an interval's probability is the area under the density over that interval. The cumulative distribution function gives the probability of a value at or below a threshold in either case. [@r46NISTDistributions]

## A discrete count

Let $X$ be the number of heads in two independent fair coin tosses. The four equally likely outcomes give mass $1/4$ at zero heads, $1/2$ at one head, and $1/4$ at two heads. The cumulative probability at one is $P(X\leq 1)=1/4+1/2=3/4$. Here a graph of probability mass can show probability directly as the height at a given count. [@r46NISTDistributions]

## A continuous waiting time

Let a waiting time be uniform between 0 and 0.5 seconds. The density is 2 per second on that interval, giving total area $2\times 0.5=1$. The interval from 0.1 to 0.3 seconds is 0.2 seconds wide, so its probability is $2\times 0.2=0.4$. The cumulative probability at 0.3 seconds is $2\times 0.3=0.6$. A density height above one per second is possible because it is probability per unit time. Probability comes from the area, and an exact time has zero area in this continuous model. [@r46NISTDistributions]

## See also

- [Probability and statistics](00-OVERVIEW.md)
