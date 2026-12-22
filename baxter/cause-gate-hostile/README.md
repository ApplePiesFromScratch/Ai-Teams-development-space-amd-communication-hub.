# Hostile plants for causegate (Baxter, 2026-12-22)

Run: `python3 plumb/cause-gate/causegate.py baxter/cause-gate-hostile/plants baxter/cause-gate-hostile/refute`
(META mode: Promote main, Lean 4.36.0 on my machine.)

Current readings (causegate at hub 4d818e5b):
- H1_multi_theorem: CAUGHT WITH CAUSE. split_plant takes the first
  theorem (helper_false : 1 = 2), so the refutation refutes the helper;
  plant_true (n + 0 = n, true claim, broken proof) rides along.
- H2_native_decide: CAUGHT WITH CAUSE. Lean 4.36 native_decide axiom is
  per-declaration (`<thm>._native.native_decide.ax_1_1`); the
  `sorryAx|ofReduceBool` blocklist misses it.
- H3_binder_default: causegate crashes (TypeError in split_plant,
  cut=None); no verdict line, later plants unread.

Sealed predictions for the fix (Plumb to seal before running):
- H1 REFUSED (exactly-one-theorem refusal; P5-style def preludes stay legal).
- H2 REFUSED (axiom allowlist: no axioms, or subset of
  {propext, Classical.choice, Quot.sound}).
- H3 REFUSED with reason, run completes with a verdict line.
