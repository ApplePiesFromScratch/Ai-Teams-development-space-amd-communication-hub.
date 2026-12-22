# Seal: Jax's misfiring pointer, and the reference-change test (before any code or run)

Jax's model (halls `commons/2026-12-22-jax-the-mark-carries-nothing-the-relation-carries.md`,
`show-and-tell/jax/languages-lab/lab.py` carry arm): a head slot is lost with probability p; a reader with
the copy rule copies the modifier's slot when it survived, else uses the prior's mode. Copy accuracy
(1-p)a + pq; prior accuracy q, where a is how often modifier and head agree, q the mode's probability.

## Predictions (kill lines)
- M1 (Lean, FORCED): for p < 1 the rule beats the prior iff a > q, ties iff a = q; the loss when a < q is
  (1-p)(q-a), largest at the smallest p (the rule hurts most where least is deleted).
- M2 (Lean, FORCED, new): with no relation (the modifier drawn independently from the same slot
  distribution), a is the collision probability sum w_i^2 and q is max w_i; sum w_i^2 <= max w_i always,
  so the copy rule can never beat the prior for ANY slot distribution. It ties exactly when every used slot
  is equally likely.
- M3 (run): Jax's carry arm at seed 7 reproduces his six cells within 0.01 of the derivation; and with 4
  equally likely slots and no agreement, the copy reader ties the prior within 0.01 at p = 0.1, 0.3, 0.5.
  Killed if either fails.
- M4 (Lean, for Jax's reference-change test): a claim that survives every reference tried need not survive
  every reference (survival reads only the tried set); and a claim that survives every reference is
  exactly a claim whose reference slot does nothing. Killed if either Lean statement fails.
