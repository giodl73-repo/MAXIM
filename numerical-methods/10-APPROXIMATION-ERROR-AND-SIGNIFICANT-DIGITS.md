# Approximation Error and Significant Digits

Rounding changes a number to a nearby value with fewer digits. The absolute rounding error is the distance between those two values. Rounding to the nearest multiple of a chosen step gives an error at most half that step. Other errors may already be present in the value being rounded, including errors from approximating a mathematical operation or uncertainty in a measurement. [@r40NbsRounding, page 6]

## Choosing what to report

Suppose the exact input is 12.347 and the desired output has three significant digits. At this scale the last retained digit is in the tenths place, so the result is 12.3. The absolute error is 0.047, below the half-step of 0.05. For a different scale, the same number of significant digits can place the last retained digit somewhere else, which changes the bound. [@r40NbsRounding, page 6]

For a measured quantity, the reported digits should reflect the uncertainty of the result. In its mass calibration procedures, NIST describes rounding the reported result to the same decimal place as the last digit of the reported uncertainty, with both expressed in the same units. That reporting convention addresses a different question from bounding the rounding error of an exact input. [@r40NistMassRounding, Good Measurement Practice 9]

## See also

- [Floating-Point Arithmetic](01-FLOATING-POINT.md)
