# Tool contracts

Run Python 3.10+ from the skill root. Point inputs at copies of the user's authorized data. Use a new output directory outside this skill. No third-party modules, network calls or game code execution. Bound untrusted input sizes before parsing.

## Discovery and handoff

- `python3 scripts/inspect_repo.py GAME` samples up to 15 candidate paths per family, excluding common build directories. Inspect files manually. A path match can be irrelevant, and empty groups can miss custom names.
- `python3 scripts/scaffold.py NEW --example cash` copies five Markdown templates, a sample model and a blank ledger. Choose cash, retry or clues. Replace the sample before drawing conclusions. Existing destinations are refused.
- `python3 scripts/audit.py NEW` reads evidence.json. Supply the precise claim in scope and a build ID in revision. Use PASS with a trace or observation, FAIL with a reproducer and next action, UNKNOWN with a discriminating next test, NA with a scope justification. Transfer remains required for educational claims. BLOCKED marks invalid entries or failures, INCOMPLETE carries unknowns, REVIEW means inspect the evidence manually. Only REVIEW exits 0. No automatic release approval. A prototype may proceed to a supervised test while human gates remain open.

## State exploration

`python3 scripts/explore.py NEW/model.json --limit 20000`. See [cash](../assets/examples/cash.json). Use distinct string scene IDs, a nonterminal start, at least one goal, optional loss terminals, integer resources [low, initial, high]. An action has a globally unique id, from and to. Optional min and max maps are inclusive guards on the pre-state. Optional delta adds signed integers simultaneously. Unspecified resources persist. Out-of-bounds transitions fail rather than clamp. Author explicit guards for capacity and model debt with a negative floor if allowed.

Breadth-first enumeration returns a shortest witness per goal, then reverse traversal finds every reachable state without a path to any declared terminal. Inspect dead ends, closed cycles, unused actions, bounds and unreachable scenes. PASS (0) means each reachable state has some terminal path and all declared content is reachable. FAIL (1) gives counterexamples. UNKNOWN (2) means exploration hit its cap. Malformed input also exits 2 with a diagnostic. Check the product of scene count and resource cardinalities first. A loss is a valid terminal. Passing cannot prove an eventual win, fairness, optimal strategy or that players know how to reach a goal. To require recoverability before a loss, inspect traces manually or make the loss a retry scene. Model a sandbox as one bounded objective. Split hidden outcomes into explicit events, never infer probabilities from path counts.

## Economy stress test

`python3 scripts/balance.py assets/examples/market.json --runs 200 --seed 7`. All units integer. At each turn collect matured invoices, pay fixed cost, fail if negative, produce within cash and capacity, sell up to demand, discard unsold units, settle after lag turns (zero settles immediately). No borrowing. On failure freeze cash and amounts still owed. Report median net balance including receivables at face value, separate stock medians and shortfall counts. This is a toy operating model, with no discounting, default, tax or real financial conclusions.

Demand is sampled uniformly with replacement from the list. Repeated entries weight outcomes. Policies share identical demand paths. Idle produces nothing, full spends up to capacity, reserve withholds lag × fixed before buying, match knows current demand and buys up to that quantity. Treat match as an information benchmark if demand is hidden. Compare outcomes under the same information before asserting dominance. Change one parameter, then test a held-out seed. Replace these policies and dynamics for other games. At most two million run-turn pairs.

## Cohorts

`python3 scripts/cohort.py assets/examples/cohort.csv`. One pseudonymous starter per row, one build/variant per file, no personal identifiers. age_days counts complete 24-hour periods since first meaningful action at a common cutoff. dN records a voluntary meaningful action in [24N,24(N+1)) hours, 1 or 0 only after the whole window, blank earlier. Do not mix rolling retention, app opens, forced classroom sessions or reminder-driven visits into this definition. If tracking was lost, isolate the affected cohort and report missingness, never impute inactivity.

On day 7 log a separate novel problem. transfer7 is rubric success and assisted7 indicates help. Use both blank if unobserved, otherwise both binary. A scheduled probe need not count as a voluntary visit. Output gives counts, denominators, descriptive Wilson intervals for observed proportions, coverage and unassisted success among unassisted attempts. Assumes independent observations. One successful attempt among one tested with many missing cannot support a population claim. No adjustment for selection, clustering or repeated testing.

## Validation

`python3 scripts/check_skill.py` runs offline contract tests and link checks. Repeat after any resource change. For behavior use [blind evaluation tasks](../assets/evals.md) in a fresh context.

## Executable transition and recovery example

`python3 scripts/replay.py assets/examples/cash.json invoice factor pay_rent` should finish with cash 2 and due 0. For every command compare uninterrupted play with serialization and restoration on either side of commit, including duplicate delivery. A command has token, action and zero-based revision. The same token with different content fails. The output log allows reconstruction using an unchanged trusted model. Replaying all history at each step is for tiny fixtures only. There is no storage durability, multiwriter coordination, migration or protection against a wholly rewritten valid history. Test the real adapter separately.

`python3 scripts/water.py` builds the [allocation case](cases.md) from demand and supply, explores the result, and enumerates strategies. The 27 plans count complete input strings even if a run ends early.
