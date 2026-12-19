# Arabic and Latin text on the same line

Arabic and Latin writing can appear together within one sentence, for example when an Arabic paragraph contains an English product name or a date. The paragraph has a base direction. Within it, a Latin name retains its left-to-right progression. Software uses the bidirectional algorithm to display the runs of text in a readable order. [@r60W3cInlineBidi, Quick answer and isolation examples]

## Which phrase owns the punctuation?

Parentheses, spaces, and some punctuation do not carry the same strong direction as letters. Their placement can depend on the runs around them and on the base direction. In a right-to-left paragraph, changing the end of a left-to-right phrase can therefore affect punctuation outside the phrase unless the phrase is isolated. [@r60W3cInlineBidi, Quick answer and isolation examples]

## Mark the scope of the direction change

On an HTML page, use direction markup on the phrase whose direction is known. If the incoming inline name can be in either direction, an isolating element such as bdi can let the browser infer its direction without having the name control adjacent punctuation. Verify the result on a whole sentence, including the text after the phrase. Reversing the stored characters would damage reading and text processing. [@r60W3cInlineBidi, Quick answer and isolation examples]

## See also

- [Orthography](50-ORTHOGRAPHY.md)
