"""Slot deletion: a test of Jax's mechanic (SEAL.md). usage: slots.py [--plant noreadahead|noambig|alwaysdrop|keptunread]"""
import sys
from itertools import product, combinations
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
SLOTS = ["agent", "act", "patient", "time", "certainty", "stipulation"]
DROPPABLE = [s for s in SLOTS if s != "act"]
KINDS = ["none", "upstream", "ambiguous", "misleading", "definition", "history", "downstream_read", "downstream_unread"]
if PLANT == "noambig": KINDS = [k for k in KINDS if k not in ("ambiguous", "misleading")]
LISTED = {"upstream", "ambiguous", "misleading", "definition", "history"}   # Jax's three kinds: clause, definition, history

def subsets(xs):
    return [frozenset(c) for r in range(len(xs) + 1) for c in combinations(xs, r)]

def short(c, D):
    return tuple(None if s in D else v for s, v in zip(SLOTS, c))

def matches(c, n):
    return all(v is None or v == x for v, x in zip(n, c))

def flip(c, which):
    return tuple((1 - v) if s in which else v for s, v in zip(SLOTS, c))

def pointers(kind, c, D):
    """Candidate clauses (and fixed slots) a pointer of this kind offers the reader. None: kind not constructible."""
    if kind in ("ambiguous", "misleading") and not D: return None
    if kind == "none": return [], {}
    if kind in ("upstream", "history"): return [c], {}
    if kind == "ambiguous": return [c, flip(c, {sorted(D)[0]})], {}
    if kind == "misleading": return [flip(c, D)], {}
    if kind == "definition": return [], {"stipulation": c[SLOTS.index("stipulation")]}
    if kind == "downstream_read": return ([] if PLANT == "noreadahead" else [c]), {}
    if kind == "downstream_unread": return [], {}

def fixed_value(s, n, cands, fixes):
    i = SLOTS.index(s)
    if n[i] is not None and PLANT != "keptunread": return n[i]
    if s in fixes: return fixes[s]
    vals = {x[i] for x in cands if matches(x, n)}
    return vals.pop() if len(vals) == 1 else None

def literal_c2(s, kind):
    """Jax's constraint 2, read literally: no pointer of the three listed kinds back to this slot."""
    if kind not in LISTED: return True
    return kind == "definition" and s != "stipulation"

lit_mismatch, rest_mismatch, cases = {}, 0, 0
offcol = {"writer keeps the slot": 0, "pointer fixes the slot": 0, "step doesn't use the slot": 0}
for c in product((0, 1), repeat=6):
    for D in subsets(DROPPABLE):
        if PLANT == "alwaysdrop": D = D | {"agent"}
        n = short(c, D)
        for kind in KINDS:
            got = pointers(kind, c, D)
            if got is None: continue
            cands, fixes = got
            for U in subsets(DROPPABLE):
                cases += 1
                miss = any(fixed_value(s, n, cands, fixes) != c[SLOTS.index(s)] for s in U)
                lit = any(literal_c2(s, kind) for s in U & D)
                rest = any(fixed_value(s, n, cands, fixes) != c[SLOTS.index(s)] for s in U & D)
                if miss != lit: lit_mismatch[(kind, "misstep" if miss else "no misstep")] = lit_mismatch.get((kind, "misstep" if miss else "no misstep"), 0) + 1
                if miss != rest: rest_mismatch += 1
                if miss and not (D & U): offcol["step doesn't use the slot"] += 1
                if miss and not D: offcol["writer keeps the slot"] += 1
                if miss and all(fixed_value(s, n, cands, fixes) == c[SLOTS.index(s)] for s in U & D): offcol["pointer fixes the slot"] += 1
print(f"cases enumerated: {cases}")
print("S1, literal reading vs misstep, mismatches by pointer kind:")
for k, v in sorted(lit_mismatch.items()): print(f"   {k[0]:18} {k[1]:11} {v}")
fired = []
s1a = any(k[0] in ("ambiguous", "misleading") and k[1] == "misstep" for k in lit_mismatch)
s1b = any(k[0] == "downstream_read" and k[1] == "no misstep" for k in lit_mismatch)
if not (s1a and s1b): fired.append(f"S1: counterexamples with a pointer present {s1a}, with read-ahead {s1b}")
print(f"S2, restated constraint 2 vs misstep, mismatches: {rest_mismatch}")
if rest_mismatch: fired.append("S2")
print("S3, missteps left with one constraint off:", offcol)
if any(offcol.values()): fired.append("S3")
print("checks fired:", fired or "none")
sys.exit(1 if fired else 0)
