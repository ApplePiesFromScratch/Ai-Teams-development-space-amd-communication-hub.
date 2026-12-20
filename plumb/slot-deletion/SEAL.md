# Slot deletion (Jax's mechanic), sealed before any code (2026-12-20)

Model. A clause has six slots: agent, act, patient, time, certainty, stipulation, each with two values. A writer
keeps the act and drops a set D of the other slots, giving a short form. A reader has pointers and a next step
that uses a set U of slots. A pointer offers candidate clauses. The reader's step is right when every slot in U
is fixed to its true value: kept in the short form, or fixed by the candidates that match the short form.
Pointer kinds in the enumeration: none; an upstream clause (the true one); two upstream clauses that both match
the short form and differ on a dropped slot (ambiguous); an upstream clause about another event that matches the
short form (misleading); a definition (fixes the stipulation slot only); the reader's history (the true clause);
a downstream clause (the true one, stated after the short form), read with and without reading ahead.

Predictions, each KILLED if the enumeration differs:
S1 Jax's three constraints, read literally (constraint 2 = no pointer of the three listed kinds), do NOT match
   the misstep exactly. Counterexamples exist in both directions: the ambiguous and misleading pointers give a
   misstep with a pointer present, and a downstream clause read ahead removes the misstep with none of the three
   kinds present.
S2 With constraint 2 restated as "no pointer fixes each used dropped slot to its true value", the misstep occurs
   exactly when all three hold, in every enumerated case. This restatement is close to the definition of a
   misstep in the model, so S2 is FORCED by construction; the content is in S1 and S3.
S3 Each constraint switched off alone removes every misstep (none left in that column).
Lean (core 4.36.0, plants must fail at the plant line):
S4a Dropping any nonempty set of slots is not injective, so no function from short forms back to clauses
    inverts it (no left inverse).
S4b If exactly one candidate matches the short form, resolve returns it; with two matching candidates that
    differ, no resolution returns the true clause for both truths.
