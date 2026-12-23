# Concentration from a linear calibration curve

A calibration line predicts instrument response from known concentration. To estimate an unknown concentration, invert that relationship. Suppose illustrative standards of 0, 1, 2 and 3 mg/L give signals of 1, 3, 5 and 7 arbitrary units. The fitted line has an intercept of 1 unit and a slope of 2 signal units per mg/L. [@r70Curve, Section 2.3.6, inverse of a linear calibration, PDF page 224]

An unknown gives 6 units. Subtract the intercept and divide by the slope, giving (6 − 1)/2 = 2.5 mg/L. Substitution recovers the measured 6. This is interpolation between the last two standards and assumes the same response for standards and sample. Real data also require a check of linearity over the range. [@r70AnalyticalRange, Evaluation of linear response across the range, page 12]
