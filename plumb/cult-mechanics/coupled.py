"""E3, written AFTER the sealed run (exploratory, not sealed): the conditions gate each other.
Reading gain and rationalising both lean on the anchor's credence c; the anchor is only
exempt from testing while it is held fixed (C2); exit cost K also scales the pull back."""
import itertools, random
from collections import Counter
from loop import GRID

def run(on, w, q, a, r, k, seed, T=200):
    C1, C2, C3, C4 = on
    rng = random.Random(seed); s, c, K = 1.0, 1.0, 1.0
    for _ in range(T):
        s += a * c
        u = rng.random()
        if u < 0.1: s += 0.5
        elif u < 0.5:
            if not (C1 and rng.random() < q):
                if not C2: c *= 0.9
                if not (C3 and rng.random() < r * c): s -= 0.5
        else:
            if C3: s += w * c
        if C4: K += k
        if s < -K: return "DISSOLVED"
    return "RUNS" if s > 1.0 else "RETAINED"

for on in itertools.product([True, False], repeat=4):
    cnt = Counter(Counter(run(on, *p, seed=sd) for sd in range(20)).most_common(1)[0][0] for p in GRID)
    tag = "".join(f"C{i+1}" if b else "--" for i, b in enumerate(on))
    print(f"{tag}  RUNS {cnt['RUNS']:3d}  RETAINED {cnt['RETAINED']:3d}  DISSOLVED {cnt['DISSOLVED']:3d}")
