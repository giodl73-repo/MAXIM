# Unicode normalization in written text

Digital text can represent the same accented letter using one code point or a base letter followed by a combining mark. For example, é can be encoded as U+00E9 or as U+0065 followed by U+0301. Unicode treats these forms as canonically equivalent. A comparison of their raw code-point sequences can still tell them apart. [@r60UnicodeNormalization, section 1, Canonical Equivalence; section 1.2, Normalization Forms]

## A small check

Apply Normalization Form C, or NFC, to both representations. Both yield the composed U+00E9 in this example. Apply NFD and both yield the base letter followed by the accent. This gives a search system or catalogue a consistent way to compare equivalent spellings while retaining the accent. The code-point lists make the comparison reproducible even if both displayed words look identical. [@r60UnicodeNormalization, section 1, Canonical Equivalence; section 1.2, Normalization Forms]

## What normalization preserves

Canonical normalization handles equivalent representations and the prescribed ordering of combining marks. It does not remove accents or translate one spelling into another. Unicode also defines compatibility forms, which can fold distinctions intended for particular uses. Decide which kind of equivalence the application needs before using a normalized string as a comparison key. [@r60UnicodeNormalization, section 1, Canonical Equivalence; section 1.2, Normalization Forms]

## See also

- [Orthography](50-ORTHOGRAPHY.md)
