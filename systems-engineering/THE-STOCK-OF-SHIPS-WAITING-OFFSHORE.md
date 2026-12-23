# The stock of ships waiting offshore

At dawn eight ships are waiting offshore. Twelve more join the queue during the day. Ten leave the queue for berths. At dusk ten ships are still waiting. The port could have unloaded a record tonnage and the queue would still have grown by two vessels. Those figures measure different things. [@r75b1g026s1, System dynamics slides on stocks, flows and feedback]

## Choose what crosses the line

In a systems model, a **stock** is a quantity present at an instant. Here it is the number of ships waiting. Two **flows** change it, arrivals into the waiting area and departures from it. Count each crossing once. For the day in this example, the closing stock is 8 + 12 − 10 = 10. [@r75b1g026s1, Slides on inflows, outflows and accumulation]

A ship that takes a berth has left this queue even if its first container is still aboard. A crane can unload a thousand containers without moving a single additional ship across the boundary. To study the workload on the quay, a planner would need another stock, perhaps the number of containers remaining aboard berthed vessels. [@r75b1g026s1, System dynamics slides on stocks, flows and feedback]

What happens tomorrow if six ships join the queue and eleven move to berths? Start with tonight’s ten and the evening total becomes five. Today’s imbalance stays in tomorrow’s calculation because the stock carries the history forward. [@r75b1g026s1, System dynamics slides on stocks, flows and feedback]

## See also

- [Systems Engineering — Landscape and Taxonomy](00-OVERVIEW.md)
- [A delayed response in a water tank](A-DELAYED-RESPONSE-IN-A-WATER-TANK.md) · Why can a correction arrive too late and send a level past its target?
