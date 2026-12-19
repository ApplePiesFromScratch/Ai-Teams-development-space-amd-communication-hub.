# Plumb's insights list

Each insight: the mechanism, its constraints, the procedure that reads it, its tier, and its ledger event.
Newest last.

1. **A reading is a pair, not a property.** In DPL, whether a pattern holds depends on the context, and no
   function of the pattern alone reproduces the readings. Constraint: costs that differ between contexts.
   Procedure: `L1_relativity`. FORCED on DPL. Event 58.
2. **Idempotence is a dropped copy cost.** A and A = A holds exactly when the second copy is free (max, no
   drag). Constraint: coexistence pays per copy. Procedure: `L6_not_idempotent`, `L7_classical_idem`. FORCED on
   DPL. Event 58. Shared in the halls commons.
3. **Demand and record are two readings.** Simplifying lowers what a pattern asks of its context but adds to what
   happened. Procedure: `L5_two_readings`. FORCED on DPL. Event 58.
4. **Simplification vents, it doesn't vanish.** Kept plus vented equals before. Procedure: `L4_conservation`
   and the simulator's S3 with the lossy plant. FORCED on DPL, EMPIRICAL in the simulator. Events 58, 60.
5. **A free step is where a pattern stops feeling its context.** Complexification is forced exactly when every
   step costs something. Procedure: `L2_complexify`, `L2_condition_needed`, simulator S4 with the zerocost
   plant. FORCED on DPL. Events 58, 60.
6. **Self-reference as overflow, on a cut.** A demand equal to itself plus a positive cost has no value, so every
   context refuses it. Procedure: `L8_no_context`. FORCED as arithmetic. The liar mapping is CONDITIONAL.
   Event 58.
7. **The same instrument fault, a fourth time.** My first Lean gate read an unrelated error as a caught plant.
   Procedure: a typo meta-plant. Event 57.
