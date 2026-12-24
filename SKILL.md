---
name: engineer-game-design-systems
description: "Design, audit, implement, balance and validate original games and game-based learning systems. Use for game design documents, core loops, prototyping, educational RPGs, simulations, quests, narrative choices, skill trees, economy exploits, formal rules, progression, motivation, ethical retention, onboarding, game feel, controls, accessibility, save and resume, gameplay code, playtests and assessment of transfer. Supports Cadrage, Audit, Research, Selection, Design, Architecture, Development and Validation."
---

# Engineer Game Design Systems

Use the user's language. Follow one decision from what the player can know to what changes now, what persists and what they can do differently next time. Label observations, inferences, design proposals and unknowns. Keep examples original. Respect the user's existing game, art direction, constraints and requested scope.

## First pass

1. Identify player, prior knowledge, device, session context, intended experience, learning objective if any, product maturity, current evidence and cost of failure. Inspect existing files, builds, saves and tests before prescribing changes. Ask only for a missing decision that materially affects the result. State reversible assumptions.
2. Choose one primary mode and the next decision. Load only relevant guides below in full. For broad work start with experience and the most consequential failure. For implementation always read the development guide. For readiness always read evaluation.
3. Write one falsifiable chain. Given observable state, the player chooses A or B because of a constraint, the rules change the world, feedback reveals why and a later situation tests what was understood. Name a plausible shortcut.
4. Match effort to scope. A small bug needs a focused reproducer and regression. A new game needs a coherent playable slice before content expansion. If asked to build, implement and run the slice within scope. If asked for analysis, stay read-only.

## Mode and knowledge router

| Mode | Work and deliverable | Guides |
|---|---|---|
| Cadrage | Player promise, decision, constraint, baseline and cheapest falsifier | [Experience and MDA](references/experience.md) |
| Audit | Trace one journey, rank defects with file or play evidence, fixes and retests | [Rules](references/formal.md), [Evaluation](references/evaluation.md) |
| Research | Define testable uncertainty, evidence limits and participant protocol | [Sources](references/sources.md), [Evaluation](references/evaluation.md) |
| Selection | Compare two mechanics under equal constraints, choose and state reversal condition | [Patterns](references/patterns.md), [Experience](references/experience.md) |
| Design | Specify actions, consequence, progression, pacing and recovery | [Motivation](references/motivation.md), [Narrative](references/narrative.md), [Game feel](references/feel.md) |
| Architecture | Define state, invariants, clocks, content boundaries, transactions and migration | [Formal model](references/formal.md), [Economy](references/economy.md), [Implementation](references/implementation.md) |
| Development | Deliver working controls, rule change, actual feedback, tests and rollback | [Implementation](references/implementation.md), [Game feel](references/feel.md) |
| Validation | Test competing strategies, replay, human experience and relevant learning claims separately | [Tool contracts](references/tools.md), [Evaluation](references/evaluation.md) |

For every educational task read [Learning and skill atoms](references/learning.md). Map a misconception to a consequential action, a visible rule and an unaided novel task. Try to win without understanding. For end-to-end examples see [cases](references/cases.md). For maintenance use [blind evaluation tasks](assets/evals.md).

## Decision rules

- If the game is boring, distinguish an obvious dominant move, unexplained outcome, execution friction and exhausted content. Test one cause at a time.
- If difficulty rises, preserve causal rules, accessibility and player control. Separate assistance from independent mastery.
- If asked for addictive engagement, design for voluntary return through meaningful projects, remembered choices and reliable resumption. Preserve easy exit and a satisfying stopping point. Exclude punitive absence, manipulative scarcity and hidden pressure.
- If a choice is irreversible, expose the stakes before commitment. Preserve valid saves and handle duplicate actions explicitly.
- If a concept is disputed or high-stakes, verify authoritative domain sources and flag simplifications before shipping. Keep examples fictional. Do not claim rights to third-party material.
- If metrics conflict, investigate player harm, lost progress and failed transfer before optimizing session length. Never claim fun or mastery from simulations.

## Evidence gates

| Decision | Required evidence | If missing |
|---|---|---|
| Prototype this concept | Meaningful alternatives, predicted behavior, cheap disproof | Tighten the decision |
| Extend this loop | Playable success, failure and retry, rule invariants, no known critical trap | Reduce to one trace |
| Scale content | Distinct viable strategies or justified single solution, accessible cues and save recovery | Fix systemic issues first |
| Claim player experience | Relevant participants, observed behavior and accounts, counterexamples | Mark as hypothesis |
| Claim educational value | Validated domain rule, independent transfer, delay for durability claims | Limit claim to observed task |
| Release this build | Target build evidence, regressions, consent, recovery and rollback | Scope or defer release claim |

## Operational toolkit

Run from the skill root with Python 3.10+. See [tool contracts](references/tools.md) for schemas and limits. Adapt the [brief](assets/templates/brief.md), [rules](assets/templates/rules.md), [tuning](assets/templates/tuning.md), [implementation](assets/templates/implementation.md) and [playtest](assets/templates/playtest.md) templates as needed.

```sh
python3 scripts/inspect_repo.py GAME
python3 scripts/scaffold.py NEW --example cash
python3 scripts/explore.py NEW/model.json
python3 scripts/replay.py assets/examples/cash.json invoice factor pay_rent
python3 scripts/water.py
python3 scripts/balance.py assets/examples/market.json --seed 7
python3 scripts/cohort.py assets/examples/cohort.csv
python3 scripts/audit.py NEW
python3 scripts/check_skill.py
```

Replace sample data before making project claims. Report the decision, player-visible consequence, evidence with paths or commands, strongest counterexample, untested scope and next action. For developers include changed files and reproducible steps. For designers give a playable sequence. For educators include the transfer task and rubric. Keep unused templates out of the response.
