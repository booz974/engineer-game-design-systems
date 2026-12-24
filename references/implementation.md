# Development, persistence and delivery

## Inspect before changing

Read repository instructions, manifests, tests and existing saves. Trace one real input through binding, command, transition, presentation, persistence and analytics. Identify which layer owns the truth and how consumers subscribe. Use the existing engine conventions. For an audit, collect file/line evidence and a replay before proposing edits. For development, keep a runnable slice throughout.

## Choose a boundary

| Case | Start with | Add complexity when |
|---|---|---|
| Turn or puzzle | Pure reducer, command history and snapshot | Undo spans multiple resources or simultaneous actors |
| Real-time | Fixed simulation, normalized input and interpolated view | Physics, replay or networking needs explicit synchronization |
| Branching story | Validated content graph and fact ledger | Procedural scenes must respect prior commitments |
| Shared economy | Authoritative transactions with revision checks | Concurrent writes, offline reconciliation or abuse matter |

Keep authored content, game state, player preferences and learning evidence separately versioned. Pin content version and random seed or event tape in replays. Store the RNG position as well as the seed when restoring midstream. If physics varies by platform, compare defined tolerances and semantic outcomes on each target.

## Transaction protocol

1. Receive (world, revision, command ID, payload). Verify ownership and payload type. Look up prior receipt by world and ID before checking stale revisions. Identical replay returns the prior outcome, conflicting reuse is rejected.
2. Validate revision and legal actions against current state. Compute next state and declarative effects. Assert invariants before exposing success.
3. Commit snapshot, receipt and durable pending effects atomically, guarded by expected revision and a unique command key. On contention reread. Deduplicate effects at the destination. A local transaction cannot guarantee a remote side effect occurred exactly once.
4. Render from committed state. Cancel speculative cues on rejection. Analytics failure cannot block play. Do not retry an uncertain payment-like action under a fresh identity.

## Save matrix

| Interrupt | Required recovery |
|---|---|
| Before commit | Old state, no consumed item or grant |
| During write | Last validated snapshot, preserve damaged bytes for authorized recovery |
| After commit before cue | New state, same receipt, optional recap |
| Two tabs compete | A single valid revision, explain conflict without silent overwrite |
| Upgrade N−1 to N | Migrate a copy, validate, keep a reversible backup and verify a second load |
| Future version or corrupt data | Preserve input, offer compatible build or explicit recovery |
| Resume after a month | Reopen resolved facts and same legal moves, no surprise decay |

## Delivery

Land a failing fixture, implement one rule behind the existing entry point, connect actual controls, verify a full play and reload, then test affected neighbors. Check cold load, lazy assets, memory after repeated exits, frame pacing, input methods, offline behavior and disposal of listeners. Use established budgets. Record regressions before proposing any budget change. A release switch must disable new writes without invalidating existing saves. Test rollback on copies. State build, device, commands, actual results and outstanding human tests.
