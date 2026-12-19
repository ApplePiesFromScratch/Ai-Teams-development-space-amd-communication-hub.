# DPL simulator: patterns propagate in one context at a rate set by their slack, reconfigure when demand
# exceeds the available gradient, and vent the dropped steps outward as one-step patterns.
# usage: sim.py [--plant truncate|lossy|zerocost]  Seeds 1..20 are sealed (KILL_LINES.md).
import random, sys
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0] * len(xs)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a); ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** 0.5
    return num / den if den else 0.0
def run(seed):
    R = random.Random(seed); K, CAP, N, TICKS = 6, 30, 40, 400
    cost = [R.randint(1, 5) for _ in range(K)]
    if PLANT == "zerocost": cost[0] = 0
    demand = lambda h: sum(cost[s] for s in h)
    pats = []
    added = 0
    for _ in range(N):
        h = [R.randrange(K) for _ in range(R.randint(1, 8))]
        if PLANT == "zerocost" and len(pats) == 0: h = [0]
        added += demand(h)
        pats.append({"h": h, "rec": [], "d0": demand(h), "props": 0, "first": None, "since": 0})
    inflight, absorbed, fails = [], 0, []
    for t in range(TICKS):
        for p in pats:
            slack = max(1, CAP - demand(p["h"]))  # FILL: the perturbation floor, rate never reaches 0
            if R.random() < slack / CAP:
                s = 0 if (PLANT == "zerocost" and p is pats[0]) else R.randrange(K)
                p["h"].append(s); added += cost[s]; p["rec"].append(("prop", s)); p["props"] += 1; p["since"] += 1
            if p["since"] > CAP + 1: fails.append(f"S4 tick {t}: {p['since']} propagations without reconfiguring")
            if demand(p["h"]) > CAP:
                before = len(p["rec"])
                h = p["h"]; i = 0
                while demand(h[i:]) > CAP: i += 1
                vent, keep = h[:i], h[i:]
                p["h"] = keep
                if PLANT != "lossy": inflight += [cost[s] for s in vent]
                p["rec"].append(("reconf", len(vent)))
                if PLANT == "truncate": p["rec"] = p["rec"][-1:]
                if len(p["rec"]) < before: fails.append(f"S2 tick {t}: record shrank {before} -> {len(p['rec'])}")
                if p["first"] is None: p["first"] = p["props"]
                p["since"] = 0
        keep_inflight = []
        for d in inflight:
            if R.random() < 0.5: absorbed += d
            else: keep_inflight.append(d)
        inflight = keep_inflight
        total = sum(demand(p["h"]) for p in pats) + sum(inflight) + absorbed
        if total != added: fails.append(f"S3 tick {t}: added {added} but accounted {total}"); break
    done = [p for p in pats if p["first"] is not None]
    rho = spearman([p["d0"] for p in done], [p["first"] for p in done]) if len(done) > 2 else 0.0
    if rho >= 0: fails.append(f"S1: rank correlation {rho:.3f} is not negative")
    return rho, len(done), fails
allf = []
for seed in range(1, 21):
    rho, n, f = run(seed)
    print(f"seed {seed:2}: {n} of 40 patterns reconfigured, rank corr(initial demand, propagations before first reconfigure) = {rho:+.3f}" + (f"  FAIL {f[0]}" if f else ""))
    allf += f
names = sorted({x.split()[0] for x in allf})
print("checks fired:", names or "none")
sys.exit(1 if allf else 0)
