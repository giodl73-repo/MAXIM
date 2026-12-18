# The continuity correction

A **continuity correction** adjusts the boundaries when a continuous distribution approximates a discrete count. The integer count 10 is represented by the interval from 9.5 to 10.5. A continuous distribution gives probability to that interval even though the single point 10 has probability zero. [@psu-normal-binomial-wave2]

## Comparing three calculations

Let X count heads in 20 independent fair coin tosses. The exact probability of 9, 10, or 11 heads is the sum of the three binomial probabilities, about 0.4966. A normal approximation uses mean 10 and variance 5.

| Calculation | Interval or counts | Probability |
| --- | --- | ---: |
| Exact binomial | Counts 9, 10, and 11 | 0.4966 |
| Normal without correction | 9 to 11 | 0.3453 |
| Normal with correction | 8.5 to 11.5 | 0.4977 |

The corrected interval covers three full unit-width bands. The uncorrected one covers only the middle band and half of each outer band. Moving the boundaries makes the area represent the intended counts more closely. The correction still leaves error from using a normal shape to represent the binomial distribution. [@psu-normal-binomial-wave2]

## See also

- [Limit Theorems](03-LIMIT-THEOREMS.md)
