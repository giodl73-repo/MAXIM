# Countermodels and Logical Validity

A deductive argument is valid if every interpretation that makes its premises true also makes its conclusion true. A countermodel is an interpretation in which the premises are true and the conclusion is false. Finding a single countermodel establishes invalidity because validity requires truth preservation in every interpretation. [@r40LogicalConsequenceSep, model-theoretic consequence]

## A two-object example

Consider the argument: everything in group A is in group B, and something is in group B, so something is in group A. Take a domain containing two objects, let group B contain one, and let group A be empty. The first premise is true because there is no member of A outside B. The second premise is true because B has a member. The conclusion is false because A is empty. In standard first-order logic, a predicate may have an empty extension even though the domain itself is nonempty. [@r40LogicalConsequenceSep, interpretations and truth preservation]

The example locates the missing assumption. The premises do not establish that anything belongs to A. If that claim were added, the interpretation would cease to be a countermodel because it would no longer satisfy every premise. [@r40LogicalConsequenceSep]

## See also

- [Logic](01-LOGIC.md)
