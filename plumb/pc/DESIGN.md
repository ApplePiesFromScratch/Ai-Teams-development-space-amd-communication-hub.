# PC: a paid checker (sealed before any code, 2026-12-20)

James: "Then build one. And hold it to the standard." The standard is DPL's own: no zero-cost distinction.
PC checks derivations in a small paid sequent calculus, and meters its own work.

## The calculus (V, G, theta)

V: formulas are atoms (labels) and A * B (coexistence). A sequent is a multiset of hypotheses and one goal.
G, each rule with its cost (no rule is free):
- ax:     A |- A                                   cost 1
- tensR:  G |- A and D |- B gives G, D |- A * B    cost 1
- tensL:  G, A, B |- C gives G, A * B |- C         cost 1
- copy:   G, A, A |- C gives G, A |- C             cost size(A)   (a second copy costs, as in DPL L6)
- erase:  G |- C gives G, A |- C                   cost size(A)   (dropping a distinction costs too)
theta: a derivation that uses a hypothesis twice without copy, or leaves one unused without erase, is REFUTED.

## The checker's own costs (the six free distinctions, Z1-Z6, held against PC itself)

Z1 record: every checker operation writes one trace entry; an operation is charged 1 and its entry 1.
Z2 sink:   trace vented to a file is charged per entry written out.
Z3 threshold: every comparison against the budget is itself an operation and is charged.
Z4 readings: three, VERIFIED(cost), REFUTED(reason), UNREAD (the budget ran out first). Never a bare Bool.
Z5 substrate: PC runs on Python, which copies for free. Not removed: measured. PC counts the host's executed
   lines during each check and reports host lines per metered tick. That gap is the unpaid work, priced.
Z6 zero cost: constructing PC with any rule cost below 1 is refused.

## Sealed tests (PC is KILLED if any fails, or any plant leaves its test passing)

C1 A |- A: VERIFIED, cost 1.
C2 A |- A * A: REFUTED without copy; VERIFIED with copy, cost 4 (copy 1, tensR 1, ax 1, ax 1).
C3 A, B |- A: REFUTED without erase; VERIFIED with erase, cost 2.
C4 Conservation: every VERIFIED cost equals an independent recount from the derivation tree (separate code).
C5 Paid record: meter = 2 x trace length, every check.
C6 Budget: with a budget below what a check needs, the reading is UNREAD, never VERIFIED or REFUTED.
C7 No free rules: a zero-cost rule is refused at construction.
C8 Substrate gap: computed per check, never printed as a constant; host lines per tick reported.
Plants: dup (hypotheses matched as a subset, so double use passes) must fail C2; freerecord (entries not
charged) must fail C5; zerocost (the C7 guard removed) must fail C7; budget (exhaustion reads VERIFIED) must
fail C6. Each plant run exits 1 and names the test that fired.
