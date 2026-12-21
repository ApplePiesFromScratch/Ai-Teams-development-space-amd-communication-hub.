# Elliptic curves and BSD, from the procedures up (part 1)

James's ask (2026-12-21): a pattern-and-process-first model of elliptic curves and the Birch and
Swinnerton-Dyer conjecture, dereified, with maximal rigor; and a check of what the claimed proof
(OpenAI, posted 2026-12-19) actually rests on.

Procedure order: read the claim's coverage and the formal statement -> SEAL.md pushed (eed0fe3) ->
counts.py run (X = 100000) -> a_p cross-check -> Lean counts and cause gate. Nothing changed after a
result; no rerun. All five sealed predictions held.

## 1. What the claim is, and what it rests on (sources opened)
- Claim: the rank part only. "For every elliptic curve E over the rationals, the rank equals the order
  of vanishing of L(E, s) at s = 1." The leading-coefficient formula is "undetermined in general"
  (OpenAI's own README, as quoted by DataCamp and OpenTools, 2026-12-20).
- What the kernel checked: Sutherland's page (https://math.mit.edu/~drew/openai-bsd/) reports 8 of 8
  checks passing for weak BSD, axioms propext, Classical.choice, Quot.sound only. The challenge is word
  for word Formal Conjectures' `weakBSD` (commit 6d4b1f31), compared textually, by `rfl`, and by a
  comparator tool. The 896-page prose manuscript is not what was checked.
- The statement (FormalConjectures/Millennium/BSD.lean, read at 428fa02):
  `∃ L, HasMeromorphicContinuation E L ∧ meromorphicOrderAt L 1 = Module.finrank ℤ E.Point`,
  where the continuation must be meromorphic on ℂ and equal the L-series on Re s > 3/2.

### Where an equivalence is asserted rather than checked
1. **The rank slot (P5, read and confirmed).** The rank is `Module.finrank ℤ E.Point`. Mathlib's
   finrank is 0 whenever the rank is infinite. The statement carries no Mordell-Weil hypothesis, and in
   Formal Conjectures Mordell-Weil itself is stated with `sorry` (EllipticCurveRank.lean line 68,
   tagged solved, proof in a fork). So "finrank = the rank" is supplied by Mordell's 1922 theorem from
   outside the statement. Sutherland's page doesn't report whether the solution proves it in Lean.
   This one rests on a theorem, not a hope, but it is not inside what the kernel checked.
2. **Formal to prose.** The kernel confirms the Lean statement follows. That Lean's `E.LSeries`,
   `E.Point` and `meromorphicOrderAt` are what Birch, Swinnerton-Dyer and Clay meant is a reading by
   the Formal Conjectures authors and reviewers. Sutherland's page says the same: a kernel doesn't say
   what a theorem states.
3. **The order of vanishing itself.** It only exists after the L-series is continued past where its
   defining product converges. Weak BSD here asserts the continuation as part of the claim, which is
   honest: the continuation is supplied, in the classical route, by modularity (the counts a_p equal a
   modular form's coefficients), itself an equivalence between two procedures.

So James's read is partly right: the kernel-checked part is not an asserted equivalence, but the steps
from formal objects to the named objects are, and one of them (the rank slot) leans on a theorem the
statement doesn't carry.

## 2. The objects as procedures (dereified)
| named object | the procedure that produces it |
|---|---|
| the curve | five stipulated integers and one cubic equation |
| N_p, a_p | count solutions mod p plus one at infinity; a_p = p + 1 - N_p, the deviation from the count you'd expect |
| L(E, s) | multiply the local factors built from each a_p, over the history of primes; converges only for Re s > 3/2 |
| order at s = 1 | the growth exponent of that accumulation, made exact only by continuation |
| rank | how fast a search for rational points keeps finding new independent ones; a search gives only lower bounds |
| Sha | the gap between the upper bound from descent (Selmer) and what the search finds; named as a group |
| regulator | the volume the found generators span under the height pairing |

BSD's rank statement: the accumulation exponent of the counting procedure equals the independence count
of the search procedure. It is an equality between two procedures' outputs.

## 3. Runs
- P1 HELD: slopes of log(prod N_p/p) against log log X (primes 1000 to 100000): 11a1 -0.008, 37a1 1.070,
  389a1 2.031, 5077a1 2.638. Order matches recorded ranks 0 < 1 < 2 < 3.
- P2 HELD: every slope within 1.0 of the recorded rank (5077a1 is the furthest, 0.36 short).
- P3 HELD: distinct rational x found (|a| <= 10000, d <= 100): 2, 13, 39, 96. 11a1 gives only its two
  torsion x-values, 5 and 16.
- a_p cross-check: the computed a_p for p <= 13 match the published q-expansions for 11a1 and 37a1
  (as I recall them, not re-fetched).
- P4 HELD (Lean, core, `lean/Counts.lean`): N_p for 37a1 and 389a1 at every prime below 30, counted by
  enumerating all (x, y) mod p in the kernel, match the Python counts (a different procedure: completed
  square and a table of squares); Hasse's bound a_p^2 <= 4p holds at each. No axioms used. Three plants
  caught with cause (refutations compile).

## Limits
Part 1. The runs read four curves with recorded ranks; the agreement between the two procedures is
EMPIRICAL on those curves, not a test of the claim for all curves. Next: a 2-descent upper bound (the
Selmer side), and L(E, 1) for 11a1 with its leading-coefficient pieces, which is where Sha's order enters.
