# Prediction intervals

A prediction interval gives a range for a future observation under a stated model and coverage level. A confidence interval for a mean response instead addresses uncertainty about the average at the chosen predictor values. In a regression, a new observation can depart from that average even if the average has been estimated precisely. [@r50PredictionInterval]

## Where the extra uncertainty enters

Suppose a fitted model predicts 20 units. At the chosen predictor value, the estimated standard error of the fitted mean is 1 unit and the residual standard deviation is 2 units. For an independent new observation in the usual constant-variance regression model, the standard error for prediction is the square root of 1² + 2², or about 2.24 units. With an illustrative coverage factor of 2, the prediction interval is about 15.53 to 24.47 units. The corresponding interval for the mean using that factor is 18 to 22. [@r50PredictionInterval]

The stated coverage depends on the model and the method used to construct the interval. Changes in the process, predictions far outside the data used to fit the model, and residual variation that differs across settings can all affect whether the reported interval achieves that coverage. [@r50PredictionInterval]

## See also

- [Sampling distributions](../probability-statistics/SAMPLING-DISTRIBUTIONS.md)

See also [Sensitivity analysis](SENSITIVITY-ANALYSIS.md).
