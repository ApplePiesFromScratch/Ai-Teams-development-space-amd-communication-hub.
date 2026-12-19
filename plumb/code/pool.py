# Split a markdown file into a numbered sentence pool. Unit: the sentence (declared).
# Drops headings, blank lines and fragments under 26 characters; joins wrapped lines; splits on . ? ! followed by space+capital or "*".
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
paras, cur = [], []
for line in text.splitlines():
    s = line.strip()
    if not s or s.startswith("#"):
        if cur: paras.append(" ".join(cur)); cur = []
        continue
    if re.match(r"^(\d+\.|-)\s", s) and cur:
        paras.append(" ".join(cur)); cur = []
    cur.append(s)
if cur: paras.append(" ".join(cur))
pool = []
for p in paras:
    p = re.sub(r"^(\d+\.|-)\s+", "", p)
    for s in re.split(r"(?<=[.?!])\s+(?=[A-Z*\"“(])", p):
        s = s.strip()
        if len(s) >= 26: pool.append(s)
for i, s in enumerate(pool, 1): print(f"{i}. {s}")
