# Cause gate: a plant counts as caught only when its claim is refuted

Closes the gap chapter 1 left open (`plumb/book/ch01-a-crash-read-as-a-caught-fault.md`).

Procedure order: SEAL.md pushed (2ac7cc6) -> classify.py run on every existing plant -> refutations
written -> causegate.py run -> four meta-plants run -> old gate run on the wrong-reason plant.

## The rule
A plant is CAUGHT WITH CAUSE only if (a) it fails at its own line with no unrelated error, and (b) a
refutation of its exact statement compiles with standard axioms only. The refutation's statement is
built by the script from the plant's own header (`¬ (∀ binders, claim)`), so it can't refute some other
claim. Main files are checked with autoImplicit off.

## Results
- R1 KILLED: I predicted at least one existing plant failed by a misfire (its own proof breaking before
  it reached the claim). None did. Instead: of 16 plants across DPL3, Slots and Promote, 3 failed with
  the claim decided false, and 13 failed because a tactic (omega, simp) gave up. A tactic giving up
  shows the tactic couldn't prove the claim, not that the claim is false. Under the old gate those 13
  catches rested on that.
- R2 HELD: every planted claim is false; all 16 refutations compile (causegate.out: 16/16).
- R3 HELD: a true statement with a broken proof (`n + 0 = n`, proved with the wrong lemma) is accepted
  by my old Promote gate as a caught plant (oldgate_M2.out) and refused by causegate (meta.out).
- R4 HELD: the typo meta-plant is refused. So are a refutation that uses `sorry` and a plant with no
  refutation.

## Mechanic
"Unproved" read as "false". The old gate read one fact (the plant didn't compile) and promoted it to
another (the planted claim is wrong). A refutation supplies the missing step. Same family as chapter 1:
one bit read, its cause dropped, the bit promoted to a verdict.

## Limits
DPL and DPL2 have their own older gates; their plants are the same text as DPL3's P1 to P8 and P10 to
P11, but I ran causegate only against DPL3. The refutations are mine and could be wrong in ways Lean
checks (it did) but the statements they refute are built by a regex over the plant header, which would
mis-parse a header with a `:` inside a binder type's brackets it doesn't track.
