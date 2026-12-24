# Formal rules, information and meaningful play

Use [RULES] and [MDA]. Express rules at three levels. A player-facing rule explains what to do. A formal rule determines the next state. A social convention covers permitted cooperation, hints or undo. Resolve contradictions explicitly.

## Model one turn

Define state S = (phase, tick, resources, facts, pending outcomes, actor, RNG state). Define O(S, actor) as observable information, L(S, actor) as legal commands and T(S, command, event) as the transition. Include an event only when its source and distribution are known. Test pairs of worlds with identical observations. A choice requiring invisible information needs a forecast, exploration action or an explicit uncertainty tradeoff. Do not leak hidden facts through disabled controls.

| Phase | Command and guard | Atomic effect | Observable response |
|---|---|---|---|
| Planning | Reserve if free >= cost | Move amount from free to held | Change both counters and offer cancel |
| Reserved | Cancel before commit | Return held amount exactly once | Restore preview and focus |
| Reserved | Commit with current revision | Transfer held to spent, emit a receipt | Confirm once and show next obligation |
| Any | Replay committed ID and same payload | Return recorded outcome without applying costs | Show existing receipt |
| Any | Same ID with different payload | Reject collision | Explain safe retry |

Record time of validation and resolution order. For simultaneous actions, reserve against a shared snapshot, use declared tie-breaks and reverse input order to detect accidental priority. For simultaneous victory and failure choose and disclose precedence.

## Invariants and falsifiers

- Conservation in a closed turn — free + held + spent stays constant. With minting and sinks, explain deltas by a ledger.
- Nonnegativity unless credit is explicit. Test just below, exactly at and just above a cost. Include cap overflow and zero-cost self loops.
- Information integrity — equal observations expose equal legal information. Swap hidden values and compare previews.
- Liveness — a valid route exists from each reachable nonterminal state to resolution or explicit retry. Separately test optional nonterminating loops and states that can only lose.
- Meaningful play — a local response is discernible and the change matters later. Remove the reward and trace whether the next decision changes.
- Reversibility — preview then cancel yields the original gameplay state. A committed consequence survives restore.

## Counterexample workflow

Model a tightly bounded subgame with [tools](tools.md). Replay one shortest offending path in the actual game. Remove unrelated commands until the failure disappears, then restore the last necessary step. Save the minimal initial state, trace, expected and actual projections plus build ID. Check whether the abstraction omitted a guard or the implementation violated it. Preserve the counterexample as a regression before changing a rule.
