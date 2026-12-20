"""check: the writing bias matrix's sealed predictions W1-W5 (SEAL.md), with planted faults that must fire."""
import sys, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itertools import permutations
from collections import Counter
from fractions import Fraction
import plm, writing
from plm import Run, PLANTS
from writing import WRITING, contexts, ALWAYS_FIT

KERNEL = "0554ef0ddd7806e3f79a99d631f44ccdf492915f604718176aa41bc3eee4566d"
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
if PLANT == "always_fit": ALWAYS_FIT.add("always_fit")
if PLANT in ("drop_child", "free_reconfig"): PLANTS.add(PLANT)
WANT = {"W_CUT": ("contract",), "W_PAD": ("speech",), "W_THREE": ("matter",), "W_STATED": ("kidney",), "W_HEDGE": ("euler",)}
fired = []
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if hashlib.sha256(open(os.path.join(here, "pl/PROCESS.py"), "rb").read()).hexdigest() != KERNEL:
    fired.append("K: kernel differs from the physics repo's")
CTX = contexts()
runs = {s: Run(WRITING, start=s).run(CTX) for s in ("uniform", "nouns")}
for s, r in runs.items():
    print(f"{s:8} cuts {r.summary()['cuts']}  meta {r.meta.total}  theta {r.summary()['theta']}  books {r.summary()['books']}")
if not all(r.summary()["books"] for r in runs.values()): fired.append("W1: books do not balance")
if runs["uniform"].summary()["cuts"] != WANT: fired.append(f"W2: cuts {runs['uniform'].summary()['cuts']}")
if runs["nouns"].summary()["cuts"] != WANT: fired.append(f"W5: nouns cuts {runs['nouns'].summary()['cuts']}")
dial = Run(WRITING, start="uniform").run(contexts(speech_miss=Fraction(0)))
dc = dial.summary()["cuts"]
print(f"dial miss 0: cuts {dc}")
if "W_PAD" in dc or "R_MEDIUM" not in dc: fired.append(f"W3: dial cuts {dc}")
ends = Counter()
for order in permutations(CTX):
    ends[tuple(sorted(Run(WRITING, start="uniform").run(order).summary()["cuts"].items()))] += 1
print(f"W4: {sum(ends.values())} orders, {len(ends)} distinct cut sets")
if len(ends) != 1 or dict(next(iter(ends))) != WANT: fired.append(f"W4: {len(ends)} distinct cut sets")
if PLANT == "free_reconfig":
    PLANTS.discard("free_reconfig"); paid = Run(WRITING, start="uniform").run(CTX).meta.total; PLANTS.add("free_reconfig")
    if runs["uniform"].meta.total < paid: fired.append(f"meta: bill {runs['uniform'].meta.total} below paid {paid}")
print("checks fired:", [f.split(':')[0] for f in fired] or "none")
for f in fired: print("  ", f)
sys.exit(1 if fired else 0)
