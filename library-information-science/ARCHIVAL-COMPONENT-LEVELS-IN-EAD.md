# Archival Component Levels in EAD

An archival finding aid can describe a collection, a series within it, a file in that series, and an individual item. Encoded Archival Description (EAD) preserves such relationships in a structured record. In EAD 4.0, components go inside the description of components, and a component can contain subordinate components. The nesting tells a reader where a description belongs in the collection. [@r40Ead4TagLibrary, descriptionOfComponents and c]

## Depth and level answer different questions

In the guide to the Langston Hughes Papers, Professional Correspondence is a series and the *Chicago Defender Column* appears within it as a folder group dated 1943–48. A reader reaching that folder group through the series can distinguish it from material about Hughes’s writing held elsewhere in the same collection. [@r40HughesFindingAid, Series II, boxes and folders 211:3570–3574]

In an EAD 4.0 description, a component at the second depth could describe a folder group in one branch and an individual item in another. The element name `c02` gives the depth in the numbered form, while the optional `level` attribute records the kind of unit described. The unnumbered `c` form also expresses hierarchy through nesting. The tag library specifies using one form consistently within a document. [@r40Ead4TagLibrary, c and c02]

The published guide illustrates the information the markup needs to preserve. A reader who finds a promising title should still be able to see the series it belongs to and the box and folder references needed to request it. [@r40HughesFindingAid, Series II] [@r40Ead4TagLibrary, identificationData]

## See also

- [Finding Aids for Community Archives](15-FINDING-AIDS-COMMUNITY-ARCHIVES.md)
- [Archival Authority Records for Creators](ARCHIVAL-CREATOR-AUTHORITY-RECORDS.md)

## Related articles

- [Finding aids for mixed-media collections](FINDING-AIDS-FOR-MIXED-MEDIA-COLLECTIONS.md)

## An office record through time

- [Two measurements for a row of office files](../public-administration/TWO-MEASUREMENTS-FOR-A-ROW-OF-OFFICE-FILES.md) · Why does a records inventory ask both how much space a series occupies and how quickly it grows?
