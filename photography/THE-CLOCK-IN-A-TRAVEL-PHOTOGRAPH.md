# The clock in a travel photograph

Two travelers photograph the same sunset. One camera records 1 January at 18:30. The other records 2 January at 02:30. A photo organizer sorting those times as written will separate the pictures by eight hours. Their file metadata can reveal whether the shutters actually opened together. [@r75b1g080s1, DateTimeOriginal and OffsetTimeOriginal, tags 36867 and 36881]

## Read the clock and its offset

In Exif metadata, **DateTimeOriginal** records the date and time attached to the original image. A companion field, **OffsetTimeOriginal**, can supply the difference between that clock and Coordinated Universal Time, or UTC. Its sign is part of the value. [@r75b1g080s1, DateTimeOriginal and OffsetTimeOriginal]

Give the first photograph an offset of −08:00. Add eight hours to its local reading to get UTC. That takes the date through midnight to 2 January at 02:30. Give the second photograph an offset of +00:00 and it already reads in UTC. The two entries now describe the same second if both clocks were accurate and their seconds fields agree. [@r75b1g080s1, OffsetTimeOriginal, tag 36881]

A camera left on home time can produce the second reading long after a flight. When an offset is absent, the specification leaves it unknown. Treating a blank as zero would silently turn an uncertain comparison into a confident one. A shared photographed event can help test the clocks. [@r75b1g080s1, DateTimeOriginal and OffsetTimeOriginal, tags 36867 and 36881]

## See also

- [Digital Workflow](07-DIGITAL-WORKFLOW.md)
- [A rotating propeller in a rolling shutter](A-ROTATING-PROPELLER-IN-A-ROLLING-SHUTTER.md) · Why can a straight blade look curved even in a sharply focused frame?
