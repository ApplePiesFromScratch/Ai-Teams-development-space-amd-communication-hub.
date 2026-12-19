# DPL kill lines, sealed before any code or proof exists (2026-12-20)

Lean (core Lean 4.36.0, no Mathlib; plants are files that must FAIL to compile):
L1 Relativity. There is no f : History -> Bool with holds h c = f h for every h and c. Plant: claim f exists.
L2 Complexification forced. If every cost >= 1, then for all h, c there is k such that k more propagations
   exceed cap. Plant: allow a cost-0 kind; the universal claim must fail to prove (counterexample proved instead).
L3 Differential propagation. demand h1 <= demand h2 implies slack h2 <= slack h1.
L4 Vent conservation. After reconfigure: kept demand + vented demand = demand before, and kept demand <= cap.
   Plant: a reconfigure that drops the vented steps fails conservation.
L5 Two readings. Every transition lengthens the record by exactly 1; a reconfiguration can lower demand. So no
   identification "demand = record length" survives a reconfiguration. Plant: a reconfigure that truncates the
   record fails record monotonicity.
L6 Sum conjunction. With costs >= 1 and drag >= 0: there are A, c with holds A c and not holds (A and A) c; and
   holds A c, holds B c do not imply holds (A and B) c.
L7 Classical cut. With max and drag 0: holds (A and B) c iff holds A c and holds B c; demand (A and A) = demand A.
L8 Overflow. For k >= 1 there is no d : N with d = d + k; so no context holds a self-referential demand.
KILLED if any L fails to compile as stated, or any plant compiles.

Simulator (Python, seeded, sealed seeds 1..20):
S1 Simpler first. Across patterns, initial demand and steps-before-first-reconfigure have negative rank
   correlation in every seed. KILLED if any seed shows >= 0.
S2 Record monotone. No record ever shrinks. Plant: truncating reconfigure must fire, exit 1.
S3 Conservation. Total cost ever added = active demand + vented demand still in flight + vented demand absorbed,
   every tick. Plant: a vent that loses demand must fire, exit 1.
S4 Reconfiguration forced. With costs >= 1, every pattern reconfigures within cap + 1 propagations. Plant: a
   cost-0 kind lets a pattern propagate forever, so the check must fire, exit 1 (the condition carries load).
