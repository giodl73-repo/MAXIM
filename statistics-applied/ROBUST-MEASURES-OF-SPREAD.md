# Robust measures of spread

The sample standard deviation and the median absolute deviation (MAD) both summarize spread in the units of the observations. Standard deviation squares deviations from the mean, so a distant point can have a large influence. MAD takes the median of the absolute distances from the sample median. It describes the spread of the central observations with less sensitivity to an isolated extreme. [@r46NISTMeasuresScale]

## Replace one measurement

| Observations | Mean | Median | Sample standard deviation | Unscaled MAD |
| --- | ---: | ---: | ---: | ---: |
| 1, 2, 3, 4, 5 | 3 | 3 | 1.58 | 1 |
| 1, 2, 3, 4, 50 | 12 | 3 | 21.27 | 1 |

The sample standard deviations use the sum of squared distances from the mean divided by four, the sample size minus one, before taking the square root. The two sums are 10 and 1,810. The absolute distances from the median are $2,1,0,1,2$ and $2,1,0,1,47$. The middle distance after sorting is 1 in both cases. [@r46NISTMeasuresScale]

## Choosing the scale

The unchanged MAD describes the stable central distances in this example. It does not say the 50 is an error or that it has no practical importance. Some software multiplies the raw MAD by about 1.4826 so it estimates the same population scale as the standard deviation under a normal model. The stated convention matters when comparing results: the table uses the raw MAD, so both entries would be about 1.48 under the normal scaling. [@r46NISTMeasuresScale] [@r46NISTScaledMAD]

## See also

- [Reliability and statistical process control](05-RELIABILITY-SPC.md)
