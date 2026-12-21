# Seal: elliptic curves and BSD from the procedures up (written before any code)

## Procedures, not objects
- A curve is a cubic equation with five integer coefficients. Nothing more is assumed.
- N_p: count the solutions mod p, plus one point at infinity. a_p = p + 1 - N_p. A counting procedure.
- The Euler product: multiply N_p / p over good primes p <= X. BSD's own 1960s procedure.
- Rank, procedure 1 (analytic side): the exponent r in "product grows like C (log X)^r".
- Rank, procedure 2 (point side): how the count of rational x-coordinates with bounded height grows.
- BSD's rank statement asserts these two procedures (made exact by analytic continuation and the
  group structure) give the same number for every curve. That equality is the claim under test.

Curves (Cremona labels, minimal models [a1,a2,a3,a4,a6]), with their recorded ranks:
11a1 [0,-1,1,-10,-20] rank 0; 37a1 [0,0,1,-1,0] rank 1; 389a1 [0,1,1,-2,0] rank 2;
5077a1 [0,0,1,-7,6] rank 3. Bad primes skipped in the product.

## Predictions (kill lines)
- P1: least-squares slope of log(prod N_p/p) against log log X, X sampled at every prime from 1000 to
  100000, orders the curves 11a1 < 37a1 < 389a1 < 5077a1. Killed if the order differs.
- P2: each slope is within 1.0 of the recorded rank. Killed for any curve off by more.
- P3: counting distinct rational x = a/d^2 (gcd(a,d)=1, |a| <= 10000, 1 <= d <= 100) on each curve,
  the counts order 11a1 < 37a1 < 389a1 < 5077a1, and 11a1 gives at most 2 (its torsion points
  (5, 5), (5, -6), (16, 60), (16, -61) share 2 x-values). Killed otherwise.
- P4 (Lean, core): N_p for 37a1 and 389a1 at every prime p < 30, computed by enumeration in Lean by
  decide, equals the Python counts, and a_p^2 <= 4p (Hasse) holds at each. Plants refuted under the
  cause gate.
- P5 (reading, not run): the Formal Conjectures weak BSD statement (google-deepmind/formal-conjectures
  at 428fa02, FormalConjectures/Millennium/BSD.lean) fills its rank slot with Module.finrank Z E.Point,
  which Mathlib sets to 0 when the module is not finitely generated; in the same repo Mordell-Weil is
  stated with `sorry` (EllipticCurveRank.lean line 68). So what the statement means rests on a theorem
  outside it. To check: whether the claimed proof's Lean development proves Mordell-Weil itself.
