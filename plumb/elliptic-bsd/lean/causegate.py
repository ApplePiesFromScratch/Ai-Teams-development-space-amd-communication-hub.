"""causegate: a plant counts as caught WITH CAUSE only if (a) it fails at its own line with no unrelated
error, and (b) a refutation of its exact statement compiles with standard axioms. The refutation's
statement is built mechanically from the plant's header, so it can't refute a different claim.
Main files are checked with autoImplicit off."""
import os, re, subprocess, sys
HOME = os.path.expanduser("~")
SETS = {"DPL3": (f"{HOME}/selfcheck/v3/lean/DPL3.lean", f"{HOME}/selfcheck/v3/lean/plants"),
        "Slots": (f"{HOME}/selfcheck/slot/lean/Slots.lean", f"{HOME}/selfcheck/slot/lean/plants"),
        "Promote": (f"{HOME}/selfcheck/promote/lean/Promote.lean", f"{HOME}/selfcheck/promote/lean/plants")}
HERE = os.path.dirname(os.path.abspath(__file__))
UNRELATED = re.compile(r"unknown (identifier|constant|tactic|namespace)|unexpected token|expected term", re.I)

def lean(src, tag):
    p = f"/tmp/cg_{tag}.lean"; open(p, "w").write(src)
    r = subprocess.run(["lean", p], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr

def split_plant(text):
    m = re.search(r"^theorem\s+(\w+)(.*?):=", text, re.M | re.S)
    prelude = text[:m.start()]; name = m.group(1); sig = m.group(2).strip()
    depth, cut = 0, None   # find the top-level ':' that separates binders from the statement
    for i, ch in enumerate(sig):
        if ch in "([{⟨": depth += 1
        elif ch in ")]}⟩": depth -= 1
        elif ch == ":" and depth == 0: cut = i; break
    binders, stmt = sig[:cut].strip(), sig[cut + 1:].strip()
    claim = f"∀ {binders}, {stmt}" if binders else stmt
    return prelude, name, claim

def kind(msg):
    if re.search(r"`decide` proved that the proposition|Tactic `rfl` failed|not definitionally equal", msg): return "DECIDED"
    if re.search(r"omega could not prove|unsolved goals|simp made no progress|linarith failed", msg): return "GAVE-UP"
    return "MISFIRE"

def check(main, pdir, rdir, label):
    src = open(main).read(); ns = re.findall(r"^end (\w+)\s*$", src, re.M)[-1]
    body = src.rsplit(f"end {ns}", 1)[0]
    if not body.lstrip().startswith("set_option autoImplicit false"):
        body = "set_option autoImplicit false\n" + body
    code, out = lean(body + f"\nend {ns}\n", f"{label}_main")
    ok = code == 0 and "error" not in out
    print(f"[{label}] main with autoImplicit off: {'compiles' if ok else 'FAILS'}")
    n_body = body.count("\n") + 1
    for f in sorted(os.listdir(pdir)):
        text = open(os.path.join(pdir, f)).read()
        code, out = lean(body + "\n" + text + f"\nend {ns}\n", f"{label}_{f}")
        errs = [int(x) for x in re.findall(r":(\d+):\d+: error", out)]
        at_line = code != 0 and errs and min(errs) >= n_body and not UNRELATED.search(out)
        blocks = re.split(r"\n(?=\S+\.lean:\d+:\d+: )", out.strip()) if out.strip() else []
        first = next((b for b in blocks if re.match(r"\S+\.lean:\d+:\d+: error", b)), "")
        k = kind(first) if code else "-"
        rp = os.path.join(rdir, f); refuted = False; why = "no refutation file"
        if os.path.exists(rp) and at_line:
            prelude, name, claim = split_plant(text)
            rsrc = body + "\n" + prelude + f"\ntheorem refute_{name} : ¬ ({claim}) :=\n" + open(rp).read() \
                   + f"\n#print axioms refute_{name}\nend {ns}\n"
            rc, rout = lean(rsrc, f"{label}_{f}_ref")
            bad = re.search(r"sorryAx|ofReduceBool", rout)
            refuted = rc == 0 and "error" not in rout and not bad
            why = "refutation compiles" if refuted else "refutation FAILS: " + rout.strip().splitlines()[0][-120:] if rout.strip() else "refutation FAILS"
        caught = bool(at_line and refuted)
        print(f"  {f:28s} fails at plant: {'yes' if at_line else 'NO '}  kind: {k:8s} {why:40.40s} -> {'CAUGHT WITH CAUSE' if caught else 'REFUSED'}")
        yield f, caught

if __name__ == "__main__":
    if len(sys.argv) == 4:   # main plants refute
        sets = {"ARG": (sys.argv[1], sys.argv[2])}
    else:
        sets = SETS if len(sys.argv) < 2 else {"META": (SETS["Promote"][0], sys.argv[1])}
    results = []
    for label, (main, pdir) in sets.items():
        rdir = sys.argv[3] if label == "ARG" else (os.path.join(HERE, "refute", label) if label != "META" else sys.argv[2])
        results += list(check(main, pdir, rdir, label))
    allc = all(c for _, c in results)
    print("causegate:", "PASS" if allc else "FAIL", f"({sum(c for _, c in results)}/{len(results)} caught with cause)")
    sys.exit(0 if allc else 1)
