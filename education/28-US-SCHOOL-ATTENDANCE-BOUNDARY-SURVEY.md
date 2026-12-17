# The U.S. School Attendance Boundary Survey

The National Center for Education Statistics collected school attendance boundaries for the 2013–14 and 2015–16 school years. The experimental survey assembled school areas for geographic analysis. Because it describes two historical school years, the collection can help reconstruct assignment geography at those dates. A question about present enrollment needs the relevant district’s current rules and maps. [@r40Sabs]

## Why a gap can appear in one school layer

The 2015–16 file includes overlapping areas for different levels of school. Its documentation describes a district that uses a K–8 school for some sixth- through eighth-graders and a middle school for others. If a reader displays only polygons classified as middle schools, the part served by the K–8 school can appear blank. That apparent gap follows from how school levels are represented. [@r40SabsTech, file structure]

A different kind of gap can occur when a district did not respond. The download includes a table identifying qualifying nonrespondents. When interpreting a map, check both the reported grade range and the district’s coverage status before drawing conclusions about which addresses had a designated school. [@r40SabsTech, file structure]

## See also

- [School Catchment Areas and Enrollment Rules](10-SCHOOL-CATCHMENTS-ENROLLMENT.md)
