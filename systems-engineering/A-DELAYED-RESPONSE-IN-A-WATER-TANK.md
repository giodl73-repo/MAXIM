# A delayed response in a water tank

A tank holds 90 liters. The target is 100. An operator orders 10 liters through a long supply pipe. A minute later the level still reads 90, so another 10 liters are ordered. When both deliveries arrive, the tank holds 110 liters. Every individual order matched the gap visible at the time. [@r75b1g027s1, The Shower, delay in a feedback loop] [@r75b1g026s1, System dynamics slides on stocks, flows and feedback]

## Count the water already on its way

This is a **balancing feedback loop**. A low reading prompts an action that should reduce the shortfall. A delay separates that action from its visible effect. The example assumes no outflow, a reliable level gauge and enough room for both deliveries. The overshoot requires no mistake in the gauge. [@r75b1g027s1, The Shower, delay in a feedback loop]

Draw a second box for water in transit. After the first order the two boxes contain 90 and 10 liters. The sum already reaches the target. Taking both boxes into account would give the second decision a different starting point. [@r75b1g026s1, Stocks as accumulations and sources of delay]

A familiar variation occurs in Geoff Dean’s example of a shower. A person trying to adjust the temperature can turn the control again while the previous adjustment is still traveling through the pipe. In both cases the latest reading tells only part of the history of the system. [@r75b1g027s1, The Shower, delay in a feedback loop]

## See also

- [Systems Engineering — Landscape and Taxonomy](00-OVERVIEW.md)
- [Where a ferry system ends](WHERE-A-FERRY-SYSTEM-ENDS.md) · How does a measure of reliability change when the last bus home counts as part of the trip?
