# DPL v2 break 2: no free sink. Vented demand stays in a shared field and lowers every pattern's available
# gradient (cap - field/N) until absorbed at rate a per tick. Compares slow absorption with instant absorption.
# usage: field.py [--plant]   (plant: the field does not lower anyone's gradient)  Seeds 1..20 sealed.
import random, statistics, sys
PLANT = "--plant" in sys.argv
def run(seed, a, coupled):
    R = random.Random(seed); K, CAP, N, TICKS = 6, 30, 40, 1500
    cost = [R.randint(1, 5) for _ in range(K)]
    demand = lambda h: sum(cost[s] for s in h)
    pats = [[R.randrange(K) for _ in range(R.randint(1, 8))] for _ in range(N)]
    field, counts, added = 0.0, [], sum(demand(h) for h in pats)
    for t in range(TICKS):
        avail = CAP - (field / N if coupled else 0.0)
        n = 0
        for i, h in enumerate(pats):
            slack = max(1.0, avail - demand(h))
            if R.random() < min(1.0, slack / CAP):
                s = R.randrange(K); h.append(s); added += cost[s]
            if demand(h) > avail:
                j = 0
                while j < len(h) and demand(h[j:]) > avail: j += 1
                field += demand(h[:j]); pats[i] = h[j:]; n += 1
        field -= a * field
        counts.append(n)
    m = statistics.mean(counts); v = statistics.pvariance(counts)
    return v / m if m else 0.0, m
wins, rows = 0, []
for seed in range(1, 21):
    slow, ms = run(seed, 0.05, not PLANT)
    fast, mf = run(seed, 1.0, not PLANT)
    wins += slow > fast
    rows.append(f"seed {seed:2}: Fano slow {slow:5.2f} (mean {ms:4.2f}/tick)  instant {fast:5.2f} (mean {mf:4.2f}/tick)")
print("\n".join(rows))
print(f"F1: slow absorption burstier in {wins} of 20 seeds (need >= 18)")
sys.exit(0 if wins >= 18 else 1)
