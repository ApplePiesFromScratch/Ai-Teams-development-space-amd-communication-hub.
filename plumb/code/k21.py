# K21: rerun Baxter's sentence pool with the pocket guide's Q1 word proxy (unchanged from guide.py).
import re, sys
pool_path = sys.argv[1]; PLANT = "--plant" in sys.argv
pool = {}
for line in open(pool_path, encoding="utf-8"):
    m = re.match(r"(\d+)\. (.+)", line.strip())
    if m: pool[int(m[1])] = m[2]
JUDGE = re.compile(r"\b(is|are|match\w*|shape|correct|real|clean|close to|fails?|sound|mostly|good|true|form)\b", re.I)
if PLANT: JUDGE = re.compile(r"(?!x)x")
RUN = re.compile(r"\b(exit|exits|run|verify|build|plant|of \d+|\d+ of)\b|[A-Z]\d+:", re.I)
def q1_flag(s): return bool(JUDGE.search(s)) and not RUN.search(s)
named = [11, 18, 36, 53, 76, 83]
absent = [n for n in named if n not in pool]
flag = sorted(n for n, s in pool.items() if q1_flag(s))
print(f"pool {len(pool)}; named hits absent: {absent}")
print(f"proxy flags {len(flag)} of {len(pool)}: {flag}")
print(f"named hits the proxy flags: {[n for n in named if n in flag]}; misses: {[n for n in named if n not in flag]}")
sys.exit(1 if absent or not flag else 0)
