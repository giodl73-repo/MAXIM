# Expected hitting times

A hitting time counts how many steps a random process takes to reach a target. Here the clock starts at zero, so the hitting time is zero if the process starts at the target. A first return time instead counts steps until the process comes back after at least one move. [@r48LancasterHitting]

## Solve by looking one step ahead

Suppose a Markov chain has states A, B, and the target T. From A, it either stays at A or moves to B, each with probability one half. From B, it either returns to A or goes to T, each with probability one half. Let a and b be the expected steps remaining at A and B. Conditioning on the first step gives a = 1 + a/2 + b/2 and b = 1 + a/2, since T has zero steps remaining. The first equation gives a = 2 + b, so the solution is a = 6 and b = 4. [@r48LancasterHitting]

## When the average is finite

From either non-target state in this example, there is at least a one-quarter chance of reaching T within the next two steps. The probability of still waiting after successive two-step blocks therefore falls at least geometrically, giving a finite expected time. If a process has a positive probability of never hitting the target, its expected hitting time is infinite when failed hits are assigned infinite waiting times. [@r48LancasterHitting]

## See also

- [Random variables](02-RANDOM-VARIABLES.md)
- [Coupling in probability](COUPLING-IN-PROBABILITY.md)
