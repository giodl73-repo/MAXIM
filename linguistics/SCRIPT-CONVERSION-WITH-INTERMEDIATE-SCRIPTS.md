# Script conversion with intermediate scripts

A script conversion maps text in one writing system to text in another. A direct transform can define the source-to-target rules itself. A composed transform can instead pass the text through an intermediate representation, called a pivot. The Unicode Common Locale Data Repository (CLDR) uses an internal representation called InterIndic to share conversion rules among several Indic scripts. [@r46CLDRTransforms]

## A mapped letter in CLDR 32.0.1

The CLDR 32.0.1 data archived by Debian define a transform named Devanagari–Bengali. Although the caller can request it as one operation, the rule file invokes Devanagari–InterIndic followed by InterIndic–Bengali. In the first stage, Devanagari क (U+0915) maps to the internal value U+E015. In the second, U+E015 maps to Bengali ক (U+0995). The pivot value is an implementation detail intended to be consumed by the target transform. One source-to-pivot rule can serve several target scripts. [@r46DevaBengali] [@r46DevaPivot] [@r46PivotBengali]

## Where distinctions disappear

The same Bengali target file maps the two pivot values for BA and VA to Bengali ব. A round trip cannot always recover which of the two letters was present in the source. A direct pairwise transform could choose a different fallback, but it too would need a way to preserve the distinction if exact recovery were required. Using a pivot reduces the number of independent mappings to maintain. The target script and the rules still determine what the output can represent. [@r46CLDRTransforms] [@r46PivotBengali]

## See also

- [Orthography](50-ORTHOGRAPHY.md)
