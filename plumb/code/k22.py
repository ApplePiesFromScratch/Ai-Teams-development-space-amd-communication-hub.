# K22: class (ii) proxy, built to k22/DESIGN.md. usage: k22.py BAXTER_POOL GUIDE_PY TCS_POOL [--plant nothing|everything]
import re, sys
bax, guide, tcs = sys.argv[1:4]
plant = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
def numbered(path):
    return {int(m[1]): m[2] for m in (re.match(r"(\d+)\. (.+)", l.strip()) for l in open(path, encoding="utf-8")) if m}
TRIGGER = re.compile(r"\b(each|every|all|no|none|only|never|always|any|provably|sound|correct|match\w*|real|clean|true|fails?)\b|\d", re.I)
if plant == "nothing": TRIGGER = re.compile(r"(?!x)x")
RUN = re.compile(r"\.(py|sh|lean|json)\b|\b(rerun|recomputed|re-ran|replay|pipefail|collectAxioms|lake build)\b|#eval|\bexit \d|`[0-9a-f]{7,}`", re.I)
BIND = re.compile(r"\b(this|that|the same|these)\s+(run|check|rerun|code|script|scan|output|audit)\b|\bmatching my\b", re.I)
def flags(seq):
    out = []
    for i, s in enumerate(seq):
        if plant == "everything": out.append(True); continue
        bound = bool(RUN.search(s)) or (i > 0 and RUN.search(seq[i - 1]) and BIND.search(s))
        out.append(bool(TRIGGER.search(s)) and not bound)
    return out
B = numbered(bax); keys = sorted(B)
fb = dict(zip(keys, flags([B[k] for k in keys])))
named = [11, 18, 36, 53, 76, 83]; b1 = sum(fb[n] for n in named)
g = open(guide, encoding="utf-8").read()
clean = re.findall(r'"([^"]+)"', g[g.index("CLEAN"):g.index("drop =")])
b2 = sum(flags(clean))
b3 = flags(["I reran pl_verify.py, exit 0.", "No check covers the 585 count."])[1]
T = numbered(tcs); tk = sorted(T); ft = [k for k, f in zip(tk, flags([T[k] for k in tk])) if f]
hand = {10, 12, 13, 17}
print(f"B1 named hits flagged {b1} of 6 {[n for n in named if fb[n]]} (need >= 5)")
print(f"B2 clean lines flagged {b2} of {len(clean)} (need <= 1)")
print(f"B3 binding plant flagged: {b3}")
print(f"Baxter pool flagged overall: {sum(fb.values())} of {len(fb)}")
print(f"TCS pool flagged {len(ft)} of {len(tk)}: {ft}")
print(f"  both: {sorted(hand & set(ft))}  proxy only: {sorted(set(ft) - hand)}  hand only: {sorted(hand - set(ft))}")
ok = b1 >= 5 and b2 <= 1 and b3 and 0 < len(hand & set(ft)) and len(ft) < len(tk)
print("K22:", "PASSES its bars" if ok else "FAILS")
sys.exit(0 if ok else 1)
