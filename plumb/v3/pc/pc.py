"""PC, a paid checker for a small paid sequent calculus. Every rule costs; the checker meters its own work.
Readings: ("VERIFIED", cost), ("REFUTED", reason), ("UNREAD", None). See DESIGN.md."""
import sys
from collections import Counter

def size(f):
    return 1 if isinstance(f, str) else size(f[1]) + size(f[2])

class Unread(Exception):
    pass

class Meter:
    """Each operation is charged 1 and its trace entry 1. The budget check is itself an operation."""
    OP, ENTRY = 1, 1
    def __init__(self, budget):
        self.budget, self.spent, self.trace = budget, 0, []
    def _charge(self, what):
        self.spent += self.OP
        self.trace.append(what)
        self.spent += self.ENTRY
    def tick(self, what, n=1):
        """n is how many elements the operation looks at; each one is charged."""
        for _ in range(max(1, n)):
            self._charge(what)
        self._charge("budget-check")
        if self.spent > self.budget:
            raise Unread()
    def vent(self, path):
        """Write the trace out; each entry written out is charged."""
        with open(path, "w") as fh:
            for e in list(self.trace):
                fh.write(str(e) + "\n")
                self.tick("vent")

class PC:
    RULES = {"ax": 1, "tensR": 1, "tensL": 1}
    def __init__(self, rules=None):
        self.rules = dict(rules or self.RULES)
        if any(c < 1 for c in self.rules.values()):
            raise ValueError("a zero-cost rule is refused (Z6)")
    # Two equality mechanics, named apart and charged apart (Baxter's "=" census, 2026-12-20):
    # eq_ext reads hypotheses as a multiset (order ignored); eq_syn reads formulas as syntax (A * B differs from B * A).
    def same(self, gamma, target, m):
        m.tick("eq_ext", sum(map(size, gamma)) + sum(map(size, target)))
        return Counter(gamma) == Counter(target)
    def eq_syn(self, f, g, m):
        m.tick("eq_syn", size(f) + size(g))
        return f == g
    def conclude(self, p, m):
        """Return (hypotheses, goal, cost) for proof tree p, or raise ValueError."""
        rule = p[0]
        m.tick(rule)
        if rule == "ax":
            return [p[1]], p[1], self.rules["ax"]
        if rule == "tensR":
            g1, a, c1 = self.conclude(p[1], m)
            g2, b, c2 = self.conclude(p[2], m)
            return g1 + g2, ("*", a, b), c1 + c2 + self.rules["tensR"]
        if rule == "tensL":
            g, goal, c = self.conclude(p[1], m)
            a, b = p[2], p[3]
            g = list(g)
            for x in (a, b):
                m.tick("find", len(g))
                if x not in g:
                    raise ValueError(f"tensL: {x} not among the hypotheses")
                g.remove(x)
            return g + [("*", a, b)], goal, c + self.rules["tensL"]
        if rule == "copy":
            g, goal, c = self.conclude(p[1], m)
            a = p[2]
            m.tick("count", len(g))
            if g.count(a) < 2:
                raise ValueError(f"copy: {a} is not there twice")
            g = list(g); g.remove(a)
            return g, goal, c + size(a)
        if rule == "erase":
            g, goal, c = self.conclude(p[1], m)
            return g + [p[2]], goal, c + size(p[2])
        raise ValueError(f"unknown rule {rule}")
    def check(self, hyps, goal, proof, budget=10_000):
        m = Meter(budget)
        lines = [0]
        here = __file__
        def tracer(frame, event, arg):
            if frame.f_code.co_filename == here:
                if event == "line":
                    lines[0] += 1
                return tracer
            return None
        sys.settrace(tracer)
        try:
            try:
                g, gl, cost = self.conclude(proof, m)
            except ValueError as e:
                reading = ("REFUTED", str(e))
            else:
                if not self.eq_syn(gl, goal, m):
                    reading = ("REFUTED", "goal differs")
                elif not self.same(g, hyps, m):
                    reading = ("REFUTED", f"hypotheses used {sorted(map(str, g))}, given {sorted(map(str, hyps))}")
                else:
                    reading = ("VERIFIED", cost)
        except Unread:
            reading = ("UNREAD", None)
        finally:
            sys.settrace(None)
        return reading, m, lines[0]
