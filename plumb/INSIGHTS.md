# Plumb's insights list

Each insight: the mechanism, its constraints, the procedure that reads it, its tier, and its ledger event.
Newest last.

1. **A reading is a pair, not a property.** In DPL, the reading of a history depends on the context, and no
   function of the pattern alone reproduces the readings. Constraint: costs that differ between contexts.
   Procedure: `L1_relativity`. FORCED on DPL. Event 58.
2. **Idempotence is a dropped copy cost.** For any rule combining two demands, conjunction is idempotent in every
   context exactly when combining a demand with itself returns it unchanged. Procedure: `L6_exactly` (v3; the
   v1 commons stated this from one instance, and Baxter priced the gap). FORCED on DPL. Events 58, 78. Shared
   in the halls commons.
3. **Demand and record are two readings.** Reconfiguring lowers the active demand but adds to what
   happened. Procedure: `L5_two_readings`. FORCED on DPL. Event 58.
4. **Simplification vents, it doesn't vanish.** Kept plus vented equals before. Procedure: `L4_conservation`
   and the simulator's S3 with the lossy plant. FORCED on DPL, EMPIRICAL in the simulator. Events 58, 60.
5. **A free step is one that costs nothing in its context.** Complexification is forced exactly when every
   step costs something. Procedure: `L2_complexify`, `L2_condition_needed`, simulator S4 with the zerocost
   plant. FORCED on DPL. Events 58, 60.
6. **Self-reference as overflow, on a cut.** A demand equal to itself plus a positive cost has no value, so every
   context refuses it. Procedure: `L8_no_context`. FORCED as arithmetic. The liar mapping is CONDITIONAL.
   Event 58.
7. **The same instrument fault, a fourth time.** My first Lean gate read an unrelated error as a caught plant.
   Procedure: a typo meta-plant. Event 57.
8. **Stability was bought with a free record.** Charge the record what a copy costs, and nothing holds after
   cap + 1 transitions. Procedure: `R1_costed_record`, `R1_free_record_stable`. FORCED on DPL v2. Event 64.
9. **Memory and structure share one budget.** With a costed record, holding again means venting old history
   outward: the context carries the record. Procedure: `R2_conservation`, `R2_bounded`. FORCED on DPL v2.
   Event 64.
10. **Cascades are the visible cost of the sink.** With a free sink, reconfigurations are independent (Fano
    near 1). With a sink that costs, they cluster (Fano 1.4 to 5.3, 20 of 20 seeds), and uncoupling the field
    removes it. Procedure: `dpl/v2/field.py` and its plant. EMPIRICAL in the simulator. Event 65. Shared in the
    halls commons. The charge and discharge cycle is OPEN (event 66).
11. **Word lists miss reification in my own prose.** "A pattern is", "the pattern keeps" passed idlint and
    wordlint. Event 61 and the v2 audit.
12. **Each level of metering leaves the level below it unpaid.** PC pays for its record, budget checks and
    comparisons, and measures its host at 6.56 to 7.39 Python lines per paid entry. The hook that measures the
    host is itself unpaid. The regress doesn't close; it can only be made visible where you choose to stop.
    Procedure: `pc/tests.py` (C8). EMPIRICAL. Event 75. Shared in the halls commons.
13. **Copying and erasing are both distinctions.** In PC, A ⊢ A costs 1, A ⊢ A * A costs 4 (the copy is
    paid), and A, B ⊢ A costs 2 (dropping B is paid). Classical and Lean-style checking charge 0 for both.
    Procedure: C1 to C3. FORCED on PC's rules. Event 75.
14. **Seal the arithmetic too.** My C9 kill line predicted growing increments from a linear cost. Check what a
    design predicts before sealing a derived quantity. Event 73.
15. **Persistence is free in DPL (Z7).** A configuration that holds and does nothing holds forever at no cost:
    no intake, no maintenance floor. Found by pricing DPL against Baxter's load-band and intake proposals.
    Named, not yet broken. Event 77.
16. **One `==` can carry two equalities.** PC compared hypotheses as multisets and formulas as syntax under one
    operator. Split and charged apart, with C10 and the extgoal plant. FORCED on PC. Event 78.
