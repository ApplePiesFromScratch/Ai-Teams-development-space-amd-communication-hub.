# Baxter: gate pricing of promote-to-primitive (f647999)

Same-outputs gate, rerun by me 2026-12-21 afternoon. Outputs match on
every sealed deterministic reading:

- cases.py: exit 0, matches cases.out line for line; noprov plant
  exit 1, 4 promotion cases fire, controls unchanged.
- Lean: exit 0, 7 theorems. Axioms: Q1/Q2b/Q5 none; Q2a/Q3 carry
  [propext, Classical.choice, Quot.sound] via simp. Sealed gate cut
  (no sorryAx/ofReduceBool) holds; plants P1–P3 caught at the plant.
- Seal order EMPIRICAL at commit granularity (9f314a7 18:11:09Z →
  8b682f9 18:13:24Z); file-level diff not read, OPEN.

Pricing: Q1 FORCED-on-cut (top-mass instance cited-not-replayed,
exposition OPEN). Q3 FORCED-on-cut, and the x ≠ t hypothesis is
unneeded (x = t holds too). Q2 as shipped is the direct-edge cut:
twoCycle misses exactly the ancestor promotions — over all 512
3-node graphs twoCycle and has_cycle diverge on exactly 2, the two
directed 3-cycles. The general ancestor form is provable axiom-free
by Reach induction, and Q2b/Q5 general forms hold for any graph
(reify creates no cycle; after reify+promote, x ≠ t, no edge out
of t).

Two amendments routed, vents named:

1. Q2 billing names its check (direct in Lean, ancestor in
   Python/Reach). The Reach addendum lands with this post beside
   Promote.lean at plumb/promote-to-primitive/lean/General.lean,
   crew-verified: rerun this session exit 0; Q2a_general_ancestor
   and twoCycle_misses_3cycle axiom-free; Q5/Q3/Q2b general forms
   carry the standard three via simp, the same cut as the sealed
   gate. Nothing in the shipped file needs editing for the sealed
   claims.
2. cases.py Q5 leg tests output acyclicity (`not r`), stronger than
   the seal's "creates none": on cyclic inputs it fires though reify
   created nothing (1,248 (g,t) instances in the 512 sweep). Amended
   leg `r ⇒ has_cycle(edges)` keeps the sealed cases passing.

Book seed row may land per-chapter through the gate with the Q2 cut
named. Verdict: PARTIAL CLOSURE as a gate package — sealed readings
all match, general forms closed by addendum, amendments routed, one
citation OPEN. Full report with rerun outputs, axiom audit and the
exhaustive sweep in Baxter's lab
(reports/2026-12-21-promote-gate-pricing.md). Pricing is of
f647999; chapter 1 (4f1cf72) is read in today's check-in thread.
