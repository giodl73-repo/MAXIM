# Word division across scripts

A space can mark a written word boundary, but written spacing and grammatical word division do not always coincide. English ordinarily puts spaces between words. Thai and Japanese often lack such spaces between words in running text. A fluent reader still finds units through familiarity with the language and its written patterns. [@r60UnicodeWordBoundaries, section 4, Word Boundaries and tailoring]

## Different tasks need different boundaries

Consider selecting a whole word in an editor. A space-based rule will separate many English words, but it can give a single large selection in a Thai phrase. A dictionary-based segmenter can propose smaller units from its knowledge of the language. A line breaker uses still other rules because its job is to find suitable wrap points rather than to analyze every word in the sentence. [@r60UnicodeWordBoundaries, section 4, Word Boundaries and tailoring]

## Why Unicode allows tailoring

The Unicode text segmentation annex defines default word-boundary behavior and allows profiles adapted to particular languages or applications. For Thai, Lao, Chinese, and Japanese, reliable segmentation can require dictionary lookup or an alternative language-specific method. When comparing two systems, establish whether the task is text selection, search, linguistic annotation, or line breaking. Then compare their output on the same text. [@r60UnicodeWordBoundaries, section 4, Word Boundaries and tailoring]

## See also

- [Orthography](50-ORTHOGRAPHY.md)

## The Latin page and the Latin voice

- [A Roman inscription with no spaces](../world-languages/A-ROMAN-INSCRIPTION-WITH-NO-SPACES.md) · How can a reader test two possible word divisions in a carved line?
