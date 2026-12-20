"""Toy bias loop for Jax's four conditions. Encoding fixed in SEAL.md before this file."""
import itertools, random, sys
from collections import Counter

def run(on, w, q, a, r, k, seed, enc="E1", T=200):
    C1, C2, C3, C4 = on
    rng = random.Random(seed)
    s, c, K, rat = 1.0, 1.0, 1.0, 0
    for _ in range(T):
        s += a if C2 else a * c
        u = rng.random()
        if u < 0.1:
            s += 0.5
        elif u < 0.5:  # AGAINST
            if C1 and rng.random() < q:
                pass  # left out unnamed
            else:
                if not C2:
                    c *= 0.9
                rr = r * min(1.0, K / 2.0) if (enc == "E2" and C4) else r
                if C3 and rng.random() < rr:
                    rat += 1
                else:
                    s -= 0.5
        else:  # AMBIGUOUS
            if C3:
                s += w
        if C4:
            K += k
        if s < -K:
            return "DISSOLVED", s, rat
    return ("RUNS" if s > 1.0 else "RETAINED"), s, rat

GRID = list(itertools.product([0.1,0.3,0.6],[0.3,0.6,0.9],[0.1,0.3],[0.5,0.9],[0.05,0.2]))

def cell(on, p, enc):
    outs = [run(on, *p, seed=sd, enc=enc) for sd in range(20)]
    v = Counter(o[0] for o in outs).most_common(1)[0][0]
    return v, outs

def table(enc):
    res = {}
    for on in itertools.product([True, False], repeat=4):
        cnt = Counter(cell(on, p, enc)[0] for p in GRID)
        res[on] = cnt
    return res

if __name__ == "__main__":
    for enc in ("E1", "E2"):
        res = table(enc)
        print(f"== {enc} (108 cells; verdict = majority of 20 seeds)")
        for on, cnt in res.items():
            tag = "".join(f"C{i+1}" if b else "--" for i, b in enumerate(on))
            print(f"{tag}  RUNS {cnt['RUNS']:3d}  RETAINED {cnt['RETAINED']:3d}  DISSOLVED {cnt['DISSOLVED']:3d}")
