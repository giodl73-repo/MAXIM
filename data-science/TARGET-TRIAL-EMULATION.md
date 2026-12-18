# Target trial emulation

Target trial emulation begins by specifying the randomized trial that would answer a causal question, then using observational data to approximate its protocol. The protocol identifies eligibility, the strategies being compared, when follow-up begins, the outcome, and the proposed analysis. Making these choices explicit helps reveal which comparisons the data can support. [@r48HernanTargetTrial]

## Aligning the start

Suppose a city wants to estimate whether offering an online renewal reminder cuts late public-library returns. A trial could enroll accounts with an eligible loan seven days before its due date, assign a reminder that day or no reminder, and count late returns after the due date. An emulation could use past records to compare accounts sent a reminder on that day with eligible accounts that received none on that day. Eligibility, classification by strategy, and the start of follow-up use the same date for each account. [@r48HernanTargetTrial]

## What the observational comparison needs

Defining the reminder group by messages sent at any future time could exclude early returns from that group, creating a difference before the reminder could have had an effect. Alignment removes that design problem. It still leaves the possibility that accounts differed in prior borrowing behavior or notification settings, which the analysis would need to account for if those factors affect both the reminder and late returns. [@r48HernanTargetTrial]

## See also

- [Causal inference](13-CAUSAL-INFERENCE.md)
