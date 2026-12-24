# Systems thinking and economic balance

Apply [SELLERS] by naming the boundary of the simulation, then trace how interactions change later options. Make a table for every stock with unit, minimum, cap, sources, sinks, converters, delay and who can observe it. Use integer minor units with an explicit rounding rule. Separate stocks from rates, cash from receivables and scheduled from settled events.

## Walk two feedback loops

An upgrade raises output, output funds upgrades. Indicate the delay and find the first turn when a small advantage becomes irreversible. A capacity cost or finite demand can limit this reinforcement. Conversely, low cash can prevent production and push cash even lower. Provide a visible recovery contract or safe retry. Plot starting conditions just above and below the threshold and inspect the discontinuity. A balancing loop with delayed replenishment can oscillate. Test alternating demand and cold starts.

## Quantify a decision

At a one-turn horizon with no stock carryover, moving from q to q+1 costs c and earns p only if demand exceeds q. The expected marginal contribution is p × P(D > q) − c. For demand uniform on 1..5, price 6 and cost 3, the third unit adds 0.6 in expectation, the fourth subtracts 0.6. A player who knows current demand has a different decision. Delays and survival constraints can make a profitable action infeasible. Validate the rule by hand before simulating.

## Balance protocol

1. Define the objective hierarchy. Survival through turn 12 might precede net resources. Document costs of variance and ties. Compare failure probability and distributions across starts, not just average wealth among survivors.
2. Enumerate idle, fixed quantity, greedy, reserve, informed and adversarial policies. Declare whether each observes demand before production. An omniscient policy marks the value of information. Compare ordinary policies on paired paths.
3. Stress demand collapse, full capacity, free inputs, late settlement, zero inventory, repeated conversion and refund after reload. For a cycle A → B → A, apply fees and actual rounding repeatedly at the smallest quantities. Block any unintended profitable closed path.
4. Vary one parameter across boundaries, then combine the two most sensitive. Reserve a seed set and content pack for confirmation. Record policy reversals. Dominance requires at least equal outcomes for every relevant opposing choice and state, with a strict advantage somewhere. A sample only suggests a candidate.
5. Tie each fix back to the intended decision. If players cannot plan because demand is hidden, compare a forecast band with a costly advance order. Avoid arbitrary penalties for successful play.

## Multi-agent economies

Build a payoff table before tuning rewards. Compare unilateral deviations, cooperative and selfish play, turn order swaps and collusion. Look for an externality where one player profits by stranding a partner. Expose commitments and give both roles actionable information. In competitive games verify mirrored starts, tie-break bias, matchmaking assumptions and quit recovery separately.
