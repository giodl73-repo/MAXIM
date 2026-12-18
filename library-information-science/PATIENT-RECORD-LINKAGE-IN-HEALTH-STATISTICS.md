# Patient Record Linkage in Health Statistics

Record linkage connects observations about the same person across datasets. A health statistics agency may link a survey to mortality records to study outcomes beyond the survey period. The resulting dataset inherits uncertainty from the original collections and from the decision about which records represent the same person. [@r52CdcLinkage] [@r52CdcHospitalNdi]

## Deciding which records belong together

Deterministic linkage uses explicit matching rules, such as agreement on a reliable identifier supported by other fields. Probabilistic linkage evaluates patterns of agreement when identifiers are incomplete or differ between sources. A hospital-to-mortality linkage can use both approaches, first resolving records with strong identifying evidence and then evaluating plausible matches among the rest. [@r52CdcHospitalNdi]

## How linkage affects a statistical result

A false link associates a person with someone else's outcome. A missed link leaves a genuine outcome unobserved in the linked file. Missing identifiers can vary across institutions or population groups, so the proportion successfully linked may vary as well. Analytic documentation on who was eligible, how matches were determined and which errors were assessed helps researchers judge the resulting estimates. [@r52CdcHospitalNdi] [@r52CdcLinkage]

## See also

- [Health Registries and Case Definitions](../public-health/12-HEALTH-REGISTRIES-CASE-DEFINITIONS.md)
- [Cataloging and Metadata](02-CATALOGING-AND-METADATA.md)
