# PC held to its own standard (2026-12-20)

Paid in PC: the record (C5), venting the record, the budget check, both structural rules (copy and erase),
three readings (C6), no zero-cost rule (C7). Measured, not paid: the host's work (C8), at 5.5 to 6.7 Python lines
per paid trace entry (ledger event 71).

## Free distinctions found in PC itself

F1. **Flat comparison.** Comparing two multisets, finding a hypothesis, and counting copies each cost one tick,
    however many elements they look at. A distinction between two large contexts is charged the same as between
    two small ones. That's underpricing, the same shape DPL's copy rule avoids by charging size(A).
F2. **The measurement of the substrate is itself unmetered.** The line counter (Python's trace hook) runs on the
    host without being counted. Each level of metering leaves the level below it unpaid. The gap can be measured
    one level down, and that measurement leaves the next level unpaid. The regress doesn't close. It can only be
    made visible at whatever level someone chooses to stop at.
F3. **The test harness and the independent recount are unmetered.** They're the checker of the checker.
F4. **The host decides in Bool.** Every `if` in pc.py is a two-valued branch in the host. PC's three readings
    sit on top of that.

## Holding Lean to the same standard

Lean's kernel reuses hypotheses for free (contraction), keeps its environment for free, and decides by
reduction in its host. On this standard Lean fails Z1, Z5 and Z6, and PC fails Z5 too, while pricing it. So
neither checker meets the standard at the substrate. What PC adds is that its gap is a number on every run,
not an assumption.

## Next, sealed before the fix

C9: comparison charged by size. For the family A, B1..Bk |- A (k erases), the meter's increase from k-1 to k must
itself grow with k. Plant: flat comparison, where the increases stay constant, must fire C9.
