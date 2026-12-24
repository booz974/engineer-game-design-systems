# Worked cases and handoff examples

All examples are fictional. Use the linked JSON for bounded rule checks. The accompanying designs extend beyond the fixtures and require separate implementation and playtests.

## FinBloom-style simulation — the profitable shortfall

Opening cash 4. Rent of 7 is due before an invoice of 8 clears. Choose immediate settlement at 6 or invoice 8. The invoice can be sold for 5 before rent. Show available and promised amounts on separate tracks. The immediate route ends at 3. Selling the invoice ends at 2. Waiting misses rent. Confirm the loss and offer retry. The [cash model](../assets/examples/cash.json) intentionally reveals a design weakness. Immediate settlement wins every time on this start. Reachability alone will still pass.

**Correction.** Introduce a second start with cash 7. Raise the cash ceiling to 15. The invoice route now pays rent with 0 cash and retains a claim of 8, while immediate ends at 6. With guaranteed later collection and a goal of maximizing final value subject to paying rent, the preference reverses. Add an explicit collection phase if settling the invoice on screen. Under other objectives, re-evaluate both routes. A learner should identify the deadline, rather than always picking a discount.

**Acceptance.** Exercise 6 and 7 opening cash, duplicate sale of the claim, interruption just after sale and rent payment with exactly 7. Resume displays the previous receipt once. For transfer, ask the learner to choose a supply contract with delayed reimbursement under two different payroll dates. Score the decision and dated explanation independently. Reject the shortcut “always take cash.”

## AcademIA-style systems lab — the missing receipt

A server accepted a mock purchase and lost its reply. The learner sees a timeout, a stable operation ID and a log viewer. Choose to replay the same operation or declare a new one. The [retry model](../assets/examples/retry.json) assumes an atomic server receipt and stable payload. After the first event there is one charge. A same-key retry returns that receipt. A new key creates a second charge. Render an event history matching each click to a durable effect.

**Correction.** The fixture always loses the reply after commitment. Add a pre-commit loss where no effect occurred, then an intentional second purchase where a fresh key is required. Distinguish the user's intent from the network attempt. Test conflicting payload, concurrent delivery, receipt expiry and crash after an external side effect. A local key alone cannot promise remote exactly-once execution. For transfer use issuing two independent tickets versus retrying one missing ticket. Require the player to predict the number of records and justify the scope of identity.

## Legal reasoning island — the disputed notice

In a fictional archive, a hearing needs a dated record and proof of receipt. A clerk and a register can be visited in either order. The [clue model](../assets/examples/clues.json) stores each fact once. A presentation opens only after both. Players can stop between discoveries. Reopen with the correct known facts and no spoilers. A hearing reached by exhaustive clicking establishes collection only.

**Correction.** Present two competing sequences with one irrelevant stamp. Ask which claim each record supports and what remains unknown. Remove a record in the transfer case so “insufficient evidence” is defensible. Use a fictional procedure until jurisdiction, date, sources and expert review are established. Never make a real-world legal conclusion from this toy rule.

## Non-educational control case — navigation

A courier steers a boat through drifting buoys. Desired feel is controllable momentum. Keep turn radius and current constant while varying braking. Compare stop distance from equal speed under touch and keyboard at two refresh rates. A camera that lags can mimic inertia. Lock it before adjusting acceleration. Preserve pause and neutralize held input on resume. Mark educational transfer NA with a scope reason.

## Water allocation — disprove a dominant shortcut

Give the player four units per day and show two districts' morning stocks. Options A, B and C allocate (3,1), (2,2) and (1,3). Demand is (2,1), (2,3), (1,3) on successive days. A surplus stays in its district. A deficit ends the attempt with the failing district identified. Show the difference between required and available units, let the player retry from the morning snapshot and allow exit.

Run `python3 scripts/water.py`. The finite model has ten reachable states. Enumerating all 27 fixed plans produces ACC and BBC. The first day's surplus changes the second decision. A constant button cannot win. The model ends at a deficit and leaves retry presentation to the host. This establishes a property of the rules, not learning. Vary demand order for a new challenge. Test transfer by asking how to divide eight meals between two shelters needing five each when the first already has two. Require a stock-based explanation as well as the allocation (3,5).
