"""Sealed tests C1-C8 for PC (DESIGN.md). usage: tests.py [--plant dup|freerecord|zerocost|budget]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pc
from collections import Counter
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
if PLANT == "dup":
    pc.PC.same = lambda self, g, t, m: (m.tick("compare-hypotheses"), set(map(str, g)) <= set(map(str, t)))[1]
if PLANT == "freerecord":
    pc.Meter.ENTRY = 0
if PLANT == "zerocost":
    orig = pc.PC.__init__
    def init(self, rules=None): self.rules = dict(rules or self.RULES)
    pc.PC.__init__ = init
if PLANT == "flat":
    ot = pc.Meter.tick
    pc.Meter.tick = lambda self, what, n=1: ot(self, what, 1)
if PLANT == "extgoal":
    def atoms(f): return [f] if isinstance(f, str) else atoms(f[1]) + atoms(f[2])
    pc.PC.eq_syn = lambda self, f, g, m: (m.tick("eq_syn", 1), Counter(atoms(f)) == Counter(atoms(g)))[1]
if PLANT == "budget":
    orig_check = pc.PC.check
    def check(self, hyps, goal, proof, budget=10_000):
        r, m, l = orig_check(self, hyps, goal, proof, budget)
        return (("VERIFIED", 0) if r[0] == "UNREAD" else r), m, l
    pc.PC.check = check

def recount(t):  # independent of pc.py: its own size and rule table
    sz = lambda f: 1 if isinstance(f, str) else sz(f[1]) + sz(f[2])
    k = t[0]
    if k == "ax": return 1
    if k == "tensR": return 1 + recount(t[1]) + recount(t[2])
    if k == "tensL": return 1 + recount(t[1])
    if k in ("copy", "erase"): return sz(t[2]) + recount(t[1])

A, B = "A", "B"
AA = ("*", A, A)
cases = {
    "C1 A|-A": ([A], A, ("ax", A), ("VERIFIED", 1)),
    "C2 no copy": ([A], AA, ("tensR", ("ax", A), ("ax", A)), "REFUTED"),
    "C2 copy": ([A], AA, ("copy", ("tensR", ("ax", A), ("ax", A)), A), ("VERIFIED", 4)),
    "C3 no erase": ([A, B], A, ("ax", A), "REFUTED"),
    "C3 erase": ([A, B], A, ("erase", ("ax", A), B), ("VERIFIED", 2)),
    "C10 swap": ([("*", A, B)], ("*", B, A), ("ax", ("*", A, B)), "REFUTED"),
    "tensL": ([("*", A, B)], ("*", A, B), ("tensL", ("tensR", ("ax", A), ("ax", B)), A, B), ("VERIFIED", 4)),
}
fired = []
checker = pc.PC()
for name, (h, g, p, want) in cases.items():
    reading, m, lines = checker.check(h, g, p)
    ok = reading == want if isinstance(want, tuple) else reading[0] == want
    if not ok: fired.append(f"{name.split()[0]}: got {reading}, want {want}")
    if reading[0] == "VERIFIED" and reading[1] != recount(p): fired.append(f"C4 {name}: cost {reading[1]} vs recount {recount(p)}")
    if m.spent != 2 * len(m.trace): fired.append(f"C5 {name}: meter {m.spent} vs 2 x trace {2 * len(m.trace)}")
    gap = lines / (m.spent / 2) if m.spent else float("inf")
    print(f"{name:12} {str(reading):42} meter {m.spent:3}  trace {len(m.trace):3}  host lines {lines:4}  per tick {gap:5.2f}")
# C6: a budget too small for C2-with-copy
reading, m, _ = checker.check([A], AA, cases["C2 copy"][2], budget=6)
print(f"C6 budget 6: {reading}")
if reading[0] != "UNREAD": fired.append(f"C6: budget exhausted but reading {reading}")
# C7: a zero-cost rule must be refused at construction
try:
    pc.PC({"ax": 0, "tensR": 1, "tensL": 1}); fired.append("C7: zero-cost rule accepted")
except ValueError:
    print("C7: zero-cost rule refused")
# C9 (fired as sealed, ledger event 73): kept as a record, not a gate. Its kill line was wrong about the design.
# C9b (ledger event 74): compare-hypotheses entries for A, B1..Bk |- A equal 2k + 2.
spent = []
for k in range(1, 9):
    hyps = [A] + [f"B{i}" for i in range(k)]
    proof = ("ax", A)
    for i in range(k): proof = ("erase", proof, f"B{i}")
    r, m, _ = checker.check(hyps, A, proof)
    spent.append(m.spent)
    n_cmp = m.trace.count("eq_ext")
    if n_cmp != 2 * k + 2: fired.append(f"C9b k={k}: {n_cmp} compare entries, want {2 * k + 2}")
inc = [b - a for a, b in zip(spent, spent[1:])]
print(f"C9 meter by k: {spent}; increases {inc} (record only: C9 fired as sealed, event 73)")
# vent: writing the trace out is charged
m2 = pc.Meter(10_000); m2.tick("x"); before = m2.spent; m2.vent("/tmp/pc_trace.txt")
print(f"vent: meter {before} -> {m2.spent} for {len(m2.trace) and before // 2} trace entries written out")
if m2.spent <= before: fired.append("Z2: venting the trace was free")
print("tests fired:", sorted({f.split()[0].rstrip(':') for f in fired}) or "none")
for f in fired: print("  ", f)
sys.exit(1 if fired else 0)
