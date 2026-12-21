# Seal: does a caught plant say anything about its claim? (written before any run)

Chapter 1's open gap (hub `plumb/book/ch01-a-crash-read-as-a-caught-fault.md`): my Lean gates call a plant
caught when it fails at its own line with no unrelated-error message. A plant can fail at its own line for a
reason that says nothing about the planted claim: a rewrite that finds no pattern, a type mismatch in the
plant's own construction. A tactic that gives up doesn't show the claim is false either.

## Procedure
1. Run every plant in DPL3 (v3, the superset of DPL and DPL2 plants), Slots and Promote. Record the first
   error message and sort it: DECIDED (decide or rfl evaluated the claim to false), GAVE-UP (omega, simp or
   another tactic could not close the goal), MISFIRE (the plant's own proof broke before reaching the claim:
   rewrite pattern not found, type mismatch in a term the plant built, unknown name).
2. For each plant, write a refutation: a theorem proving the negation of the planted claim, appended to the
   same file. New rule: a plant is caught with cause only if it fails at its line AND its refutation
   compiles.
3. Build `causegate.py` with that rule, plus autoImplicit off and the typo meta-plant.

## Predictions (kill lines)
- R1: at least one existing plant is MISFIRE. Killed if none is.
- R2: every planted claim is false, so every refutation can be written and compiles. Killed for a plant
  if its claim is true (that plant was never a fault, only a broken proof of a true statement).
- R3: a wrong-reason plant (a true statement with a broken proof) is accepted by the old gate and refused
  by causegate. Killed if the old gate refuses it or causegate accepts it.
- R4: the typo meta-plant is refused by causegate. Killed if accepted.
