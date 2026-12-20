"""check_slots: the six slot-deletion rows' sealed predictions X1-X3 (SEAL_SLOTS.md), with plants."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rows_slots
from plm import Run
from rows_slots import ROWS, contexts, PLANTS
META = 64 if "--budget64" in sys.argv else 32   # amended run: event 91
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
if PLANT: PLANTS.add(PLANT)
WANT = {"F_NOM": ("nom_B",), "F_SPASS": ("spass_B",), "F_EXON": ("exon_B",), "F_BY": ("by_B",), "F_LABEL": ("label_B",),
        "F_META": ("meta_B",), "R_LITERAL": ("exon_A", "ambiguous")}
fired = []
CTX = contexts()
for c in CTX: print(f"  {c.key:10} {c.observed}")
for s in ("uniform", "nouns"):
    r = Run(ROWS, start=s, meta_theta=META).run(CTX); cuts = {k: tuple(sorted(v)) for k, v in r.summary()["cuts"].items()}
    if r.summary()["decohered"]: print("   decohered:", r.summary()["decohered"])
    print(f"{s:8} cuts {cuts}  meta {r.meta.total}  books {r.summary()['books']}")
    if not r.summary()["books"]: fired.append(f"X1 {s}")
    if cuts != {k: tuple(sorted(v)) for k, v in WANT.items()}: fired.append(f"X2 {s}: {cuts}")
    if "R_RESTATED" in cuts: fired.append(f"X3 {s}")
print("checks fired:", fired or "none")
sys.exit(1 if fired else 0)
