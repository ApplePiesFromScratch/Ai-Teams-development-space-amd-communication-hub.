"""Procedures only: count points mod p, multiply N_p/p, fit the growth exponent; search rational x."""
import math, sys, json
import numpy as np

CURVES = {"11a1": ([0,-1,1,-10,-20], 0, [11]), "37a1": ([0,0,1,-1,0], 1, [37]),
          "389a1": ([0,1,1,-2,0], 2, [389]), "5077a1": ([0,0,1,-7,6], 3, [5077])}

def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def Np(a, p):
    a1, a2, a3, a4, a6 = a
    if p == 2:  # direct count
        return 1 + sum(1 for x in range(2) for y in range(2)
                       if (y*y + a1*x*y + a3*y - (x**3 + a2*x*x + a4*x + a6)) % 2 == 0)
    b2, b4, b6 = a1*a1 + 4*a2, 2*a4 + a1*a3, a3*a3 + 4*a6
    x = np.arange(p, dtype=np.int64)
    rhs = (((4*x % p) * x % p) * x + b2 * (x*x % p) + 2*b4*x + b6) % p   # Y^2 = rhs, Y = 2y + a1 x + a3
    sq = np.zeros(p, np.int64); r = np.arange(p, dtype=np.int64); np.add.at(sq, (r*r) % p, 1)
    return 1 + int(sq[rhs].sum())

def euler(a, bad, X):
    ps = primes(X); logprod = 0.0; out = []
    for p in ps:
        p = int(p)
        if p in bad: continue
        logprod += math.log(Np(a, p) / p)
        out.append((p, logprod))
    return out

def slope(series, lo=1000):
    pts = [(math.log(math.log(p)), lp) for p, lp in series if p >= lo]
    xs, ys = np.array([u for u, _ in pts]), np.array([v for _, v in pts])
    return float(np.polyfit(xs, ys, 1)[0])

def xsearch(a, A=10000, D=100):
    a1, a2, a3, a4, a6 = a; b2, b4, b6 = a1*a1 + 4*a2, 2*a4 + a1*a3, a3*a3 + 4*a6
    found = set()
    for d in range(1, D + 1):
        d2, d4, d6 = d*d, d**4, d**6
        for n in range(-A, A + 1):
            if math.gcd(n, d) != 1: continue
            v = 4*n**3 + b2*n*n*d2 + 2*b4*n*d4 + b6*d6
            if v >= 0 and math.isqrt(v)**2 == v: found.add((n, d))
    return sorted(found)

if __name__ == "__main__":
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    res = {}
    for name, (a, rank, bad) in CURVES.items():
        s = euler(a, bad, X); sl = slope(s)
        xs = xsearch(a)
        res[name] = {"rank_recorded": rank, "slope": round(sl, 3), "log_prod_at_X": round(s[-1][1], 3),
                     "x_count": len(xs), "x_first": xs[:6]}
        print(name, res[name], flush=True)
    json.dump(res, open("counts.json", "w"), indent=1)
