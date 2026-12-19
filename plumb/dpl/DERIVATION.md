# Differential propagation logic (DPL): derivation from "The useful pattern"

Source: James's diary text (c. 2024, "morning coffee"), as relayed 2026-12-20. Each operation below names the
lines it comes from. Every choice the text does not make is marked FILL (mine, STIPULATED).

## V (alphabet)

- A step: a label s in N for one relational interaction. Labels name kinds of interaction; they carry nothing.
- A loaded history h: a finite list of steps ("the contextual shifts and relational interactions patterning that
  came prior").
- A context c = (cost, cap). cost : N -> N is what each step kind demands of this context's gradients ("relative to
  available gradients of a context"); cap is the available gradient. FILL: one number for the available gradient.
- A reading: holds or reconfigures. A reading belongs to a pair (h, c), never to h alone.

## G (operations)

- demand(h, c) = sum of cost(s) over the steps of h. Text: "the loaded history sets the gradients demands".
  FILL: additivity.
- holds(h, c) iff demand(h, c) <= cap. Text: "coherence gradients it remains stable in".
- slack(h, c) = cap - demand(h, c): steps of unit cost left before the pattern can't propagate unchanged. Text:
  "the simplest patterns ... will propagate the fastest". FILL: rate read as slack.
- propagate(h, s) = h ++ [s]. Text: "even the simplest perturbation will build in complexity".
- reconfigure(h, c), when demand > cap: keep the longest recent suffix whose demand fits cap; vent each earlier
  step as its own one-step pattern, outward. Text: "patterns reconfigure to more relationally coherent
  structuring", "venting simplicity back into the gradient field". FILL: which part is kept (recent suffix).
- record: an append-only list of transitions (propagate s, reconfigure). Text: "complex patterns simplify (but this
  is still change = more loaded history of having simplified)", "loaded history only accumulates".
  Two readings, kept apart: demand (what the active configuration asks of the context) and record (what happened).
- coexist(A, B), the conjunction: demand = demand(A) + demand(B) + drag. Text: "relational drag, this is the gradient
  demands of loaded histories meeting the gradient demands of other relational structures". FILL: drag a constant
  d >= 0 per meeting.

## theta (where it refuses)

- A configuration with demand > cap is refused as stable in that context: it reconfigures.
- A demand defined as its own value plus a positive cost has no finite value, so every context refuses it
  ("a paradox is simply a load overflow of a specific system's allowable values", read as a construction here,
  not as a claim about every paradox).
- cap = 0 with all costs >= 1 refuses every non-empty pattern.

## The classical cut (named, so it can be compared)

Replace coexist's sum by max and set drag to 0, and make cost the same in every context. Then conjunction is
idempotent and a reading no longer needs its context. The kill lines test what this cut removes.
