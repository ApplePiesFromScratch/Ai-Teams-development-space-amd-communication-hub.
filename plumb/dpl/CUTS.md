# Where models cut the pattern, or add a carrier to hold it

Each cut is read off a DPL theorem: drop the operation the theorem uses, and see what the output loses.

1. **The context cut (L1).** A truth value fixed for a proposition alone is a reading with its context
   curried away. L1 shows that in DPL no function of the history alone matches the readings, so a context-free
   truth value has to be added from outside. That's step 3 of the breakdown in the text: assert
   non-relationality of something only stated relationally.
2. **The copy-cost cut (L6, L7).** Classical conjunction is idempotent: A and A is A. In DPL that holds only
   under the classical cut (max, no drag), where the second copy is free. With coexistence paying per copy,
   idempotence and conjunction-introduction both fail. So idempotence is exactly the dropped cost of keeping a
   second copy. Agreement, not identity: linear logic also drops contraction for resource reasons, but its
   resources are not gradients, and nothing here shows the two are one.
3. **The record cut (L5).** A model that keeps only present state drops the record. A model that equates the
   record with the present demand can't let a pattern simplify without erasing history. DPL keeps two readings,
   and L5 shows any identification of them breaks at the first reconfiguration. The text keeps both ("this is
   still change = more loaded history of having simplified").
4. **The lossless-collapse cut (L4).** A reconfiguration that lowers demand and emits nothing has to lose demand.
   The lossy plant is exactly that, and it fails conservation. In DPL, simplification costs something visible:
   the vented steps.
5. **The two-value cut (L8).** A semantics with only true and false has nowhere to put a demand with no finite
   value, so it has to assign one, and the assignment is what gets called a paradox. DPL refuses it in every
   context. Scope: L8 is arithmetic. Reading the liar as "a demand equal to itself plus one step" is my mapping
   (CONDITIONAL), and it isn't a proof that every paradox is overflow. The text flags the same limit itself ("I
   have not checked the mathematics of this yet").
6. **The free-step cut (L2).** "Even the simplest perturbation will build in complexity" needs every step to
   cost something. A free step is one the context can't feel, and a pattern made of free steps can repeat
   forever. A model where some interaction costs nothing lets a pattern persist without load.

## Where I added things (my own fills, so they can be priced)

Additive demand. One number for the available gradient. Keeping the most recent suffix. Rate read as slack,
with a floor of one. A constant drag. The labels `Ctx`, `Hist`, `Ev` are names for parameters and lists, not
things. If any theorem above depends on a fill in a way the text doesn't support, that theorem says something
about my fill, not the pattern.

## Where the text adds more than DPL can check

The physics readings (whirlpools, particles, black holes, Hawking radiation, decoherence) name no procedure in
the text, and DPL doesn't test them. They're outside this cut: OPEN, not refused.
