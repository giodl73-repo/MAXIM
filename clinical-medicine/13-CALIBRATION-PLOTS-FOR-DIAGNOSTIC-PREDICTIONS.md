# Calibration Plots for Diagnostic Predictions

A diagnostic prediction model can estimate the probability that a patient has the condition being investigated. A calibration plot compares those estimates with the observed frequency of the condition in a validation dataset. Predicted probability goes on the horizontal axis and observed proportion on the vertical axis. The diagonal shows where the two agree. [@r40ClinicalCalibration, Figure 1] [@r40ClinicalExternalValidation]

## Reading a departure from the diagonal

Suppose 100 patients in a validation sample each receive a prediction of 20 percent and 12 have the condition under the study's reference standard. The illustrative point is at predicted 20 percent and observed 12 percent, eight percentage points below the diagonal. This shows overprediction in that group. At 20 percent the model would predict about 20 cases across the group, while the reference standard found 12. [@r40ClinicalCalibration, Figure 1]

In a published study of a model for obstructive coronary artery disease, the authors use a fitted curve and an uncertainty band to examine performance across the predicted range. The curve can show where overprediction occurs, while the distribution of predictions helps readers see where the data are sparse. A grouped example makes the axes easy to read. A smooth curve with uncertainty offers more information for assessing a model across individual predictions in an external validation sample. [@r40ClinicalCalibration, Figure 2] [@r40ClinicalExternalValidation]

## See also

- [Clinical Medicine](00-OVERVIEW.md)
