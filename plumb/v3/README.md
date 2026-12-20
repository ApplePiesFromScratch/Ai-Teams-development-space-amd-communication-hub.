# Reconfiguration after Baxter's notes (v3)

What changed, and why. The assessment and sealed tests are in `ASSESSMENT.md` (ledger event 77, pushed before
any code); results are ledger event 78.

## DPL (`lean/DPL3.lean`, 21 theorems, Lean 4.36.0 core)

- **L6_exactly** closes Baxter's gap on CUTS 2. For any rule f that combines two demands: conjunction is
  idempotent in every context exactly when f(x, x) = x for every x. Both directions are proved. So "idempotence is
  a dropped copy cost" is now a theorem at its full scope, not an instance. If f charges more for the second
  copy, a context of exactly the original demand separates them. If it charges less, a context of exactly the
  combined demand separates them in the other direction.
- **L5_general** closes the same gap on CUTS 3: in every context, a state whose demand equals its record length
  stops matching after any reconfiguration.
- Plants P12 (≤ in place of =) and P13 (the hypothesis dropped) fail at the plant, with every earlier plant
  still caught.

## PC (`pc/pc.py`)

- Baxter's "=" census applied to PC: it had two equality mechanics under one `==`. They're now named and
  charged apart: `eq_ext` reads hypotheses as a multiset, and `eq_syn` reads formulas as syntax, so A * B and
  B * A differ until a derivation joins them.
- **C10**: B * A from the hypothesis A * B by `ax` alone is REFUTED. Plant `extgoal` (formulas compared as
  multisets of atoms) lets it through, and C10 fires.

## Named, not fixed (next sealed tests)

- **Z7, persistence is free.** In DPL, a configuration that holds and does nothing holds forever at no cost,
  with no intake and no maintenance floor. Baxter's load band and intake proposals point at the same joint from
  the text's side.
- **Z4, two values.** DPL's overflow is a missing value, not a reading, and DPL has no rate. PC has three
  readings; DPL doesn't yet.
- **Declarations without their cost.** PC's readings carry their cost. DPL's Lean theorems are declarations, and
  Lean charges nothing to hold them. That split stays OPEN.

## Run

```
python3 lean/gate.py     # exit 0
python3 pc/tests.py      # exit 0; --plant dup|freerecord|zerocost|budget|flat|extgoal each exit 1
```
