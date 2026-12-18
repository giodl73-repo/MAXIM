# The birthday problem

Under the standard birthday model, a group of 23 people has about a 50.7 percent chance of containing at least two people with the same birthday. The model ignores leap day, gives each of the 365 dates equal probability, and treats people's birthdays as independent. [@r42StanfordBirthday]

## Count the cases with no match

The first person can have any birthday. Given that earlier birthdays are all different, the second person must avoid one occupied date, the third must avoid two, and the twenty-third must avoid 22. Multiplying those conditional probabilities gives the chance that all birthdays are different:

**P(no match) = (365/365) × (364/365) × (363/365) × … × (343/365) ≈ 0.493.**

The probability of at least one match is the complement, **1 − 0.493 ≈ 0.507**. [@r42StanfordBirthday]

## Any pair versus one person's birthday

If one person is specified in advance, only the other 22 people can match that person's birthday. The chance is **1 − (364/365)²²**, or about 5.9 percent. By contrast, a group of 23 has 253 pairs that could match. Those pair events cannot simply be added because more than one pair can match in the same group. [@r42StanfordBirthday]

## See also

- [Bayes' theorem](99-BAYES-THEOREM.md)
