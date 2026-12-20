# DPL held to its own standards (2026-12-20)

DPL's own standards, as its theorems state them: a reading needs its context (L1); a second copy costs (L6);
reconfiguration loses nothing (L4); the record only grows (L5); every step costs something, or complexification
isn't forced (L2). The text adds one more, as James asked today: no zero-cost distinction.

## Zero-cost distinctions DPL v1 relies on

Z1. **The record is free.** Every transition adds to the record, and the record is charged against no context.
    DPL v1 keeps unlimited history at no cost. That contradicts the text ("the loaded history sets the gradient
    demands") and DPL's own L6 (copies cost). The record is the biggest free distinction in the logic.
Z2. **The sink is free.** In the simulator, vented demand is absorbed by the field and then affects nothing.
    The context never feels what was vented into it.
Z3. **The threshold is free.** `holds` is a sharp cut at cap: demand = cap holds and cap + 1 doesn't, and
    keeping that boundary costs nothing.
Z4. **The readings are two-valued.** `holds` returns a Bool. L8's overflow has no reading inside DPL; it shows
    up only in Lean's metatheory as "no such d". So DPL fails its own L8 standard in the same way it says
    classical semantics does.
Z5. **The checker copies for free.** Lean reuses a hypothesis as often as it likes, which is the contraction
    DPL's L6 says costs. DPL's theorems are readings in Lean's cut, and Lean doesn't meet DPL's standard. That's
    a named cut, not a contradiction, and it holds for any checker I'd swap in.
Z6. **Costs may be zero.** DPL v1 allows a free step kind. L2 already shows what that buys: a pattern made of
    free steps never complexifies.

## Wording that reified the pattern (my docs, v1)

"A pattern is a loaded history" (an identity copula). "The pattern keeps", "what a pattern asks", "a pattern
stops feeling its context" (the pattern made into a doer). In DPL nothing does anything: there are functions
on a history and a context. idlint and wordlint passed all of these (ledger event 61), so the word proxies missed
them again. The fix is in the v2 wording; v1 stays as it was, with this note.
