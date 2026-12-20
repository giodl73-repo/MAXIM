# Signal detection in psychological experiments

A signal detection experiment includes trials with a signal and trials without one. Reporting a signal on a signal trial is a hit. Reporting one on a noise-only trial is a false alarm. A person can increase their hit rate by answering yes more often, which can also increase false alarms. Both rates are needed to estimate sensitivity separately from response strategy. [@r65B370A, decision criterion and sensitivity]

## Calculate sensitivity from a trial table

| Trial type | Yes | No | Total |
| --- | ---: | ---: | ---: |
| Signal present | 80 | 20 | 100 |
| Signal absent | 20 | 80 | 100 |

The illustrative hit rate is 0.80 and the false-alarm rate is 0.20. In the equal-variance Gaussian model, transform each rate with the inverse standard normal cumulative distribution and subtract the second result from the first. The transformed values are approximately 0.842 and −0.842, giving *d′* of about 1.68. For a comparison condition, record both rates again so that a change in the tendency to say yes remains visible. [@r65B370A, estimating d-prime]

## See also

- [Psychology — Overview](00-OVERVIEW.md)
