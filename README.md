# Engineer Game Design Systems

A portable agent skill for designing, building and testing original games. Start from the decision a player makes. Follow it through the rules, the visible result, the next strategy and the saved world. For educational games, test whether the same knowledge works on a new problem.

## Use it

Clone this repository into a skill directory supported by your agent, or point an agent at [SKILL.md](SKILL.md) with the full repository available. Keep relative paths intact. The skill responds in the user's language. Python 3.10+ runs the optional tools with the standard library, offline. Run commands from the repository root.

```sh
git clone https://github.com/booz974/engineer-game-design-systems.git
cd engineer-game-design-systems
python3 scripts/check_skill.py
python3 scripts/explore.py assets/examples/cash.json
python3 scripts/scaffold.py ../my-game --example retry
python3 scripts/audit.py ../my-game
```

A fresh audit intentionally reports missing evidence. Complete the generated handoff as you test. See the [tool contracts](references/tools.md) for verdicts and model limits.

## Try a task

- **Cadrage & Selection** — “Choose a two-minute mechanic for teaching settlement delays. Compare two options and specify the cheapest way to reject one.”
- **Audit** — “Find why the first three turns always play the same. Reproduce the dominant choice and keep a regression trace.”
- **Design & Architecture** — “Design a mystery where clues can arrive out of order. Show what survives interruption.”
- **Development** — “Implement a playable input-to-consequence slice in this repo. Test duplicate input, save migration and keyboard access.”
- **Validation** — “Separate what simulation proves from what requires learners. Give a scoped decision with counterexamples.”

## Inside

| Start here | Use it for |
| --- | --- |
| [Agent instructions](SKILL.md) | Mode selection, deliverables and evidence gates |
| [Worked cases](references/cases.md) | Cash timing, retry semantics, branching investigations |
| [Sources](references/sources.md) | Frameworks, books, evidence strength and limits |
| [Evaluation tasks](assets/evals.md) | Blind regression prompts and scoring rules |
| [Tool guide](references/tools.md) | Inspect, scaffold, explore, simulate, audit and analyze |

The examples are original, fictional teaching models. They contain no production data. A passing model check cannot establish enjoyment, accessibility, transfer or long-term return.
