# The histogram on the camera screen

The camera screen flashes a warning over a white sail. The raw file later reveals seams in the same patch of cloth. A warning can be entirely accurate about the camera’s rendered preview while the original sensor data still distinguish one part of the sail from another. [@r75b1g079s1, In-camera JPEG comparison and raw numerical range] [@r75b1g079s2, Clipping points, channel saturation and highlight warning]

## Which numbers reach the edge?

A histogram counts pixels at each recorded level. On many cameras the display comes from the JPEG rendering, even when the photograph is saved as raw. Its values depend on the camera’s rendering settings. A separate raw histogram counts the measurements in the file before that particular display conversion. [@r75b1g079s1, In-camera JPEG comparison and raw numerical range]

Suppose two bright measurements in one channel have values of 3,800 and 3,900 in an idealized 12-bit file with a usable ceiling of 4,095. A steep display adjustment might map both to the brightest output white. A gentler rendering can still distinguish them. If both were already recorded at the sensor’s ceiling, no adjustment of that channel could reconstruct their original difference. [@r75b1g079s1, In-camera JPEG comparison and raw numerical range] [@r75b1g079s2, Clipping points, channel saturation and highlight warning]

The actual clipping point varies with the camera and settings. Check the individual raw channels for the area in question. A red channel at its limit and two channels still below theirs give a different problem from complete saturation across all three. [@r75b1g079s2, Clipping points, channel saturation and highlight warning]

## See also

- [Digital Workflow](07-DIGITAL-WORKFLOW.md)
- [The clock in a travel photograph](THE-CLOCK-IN-A-TRAVEL-PHOTOGRAPH.md) · How can two cameras record the same sunset under different dates after a flight?
