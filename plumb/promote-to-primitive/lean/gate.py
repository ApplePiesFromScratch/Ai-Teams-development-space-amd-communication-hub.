# Promote gate: the main file compiles with only standard axioms; every plant must fail AT its planted theorem,
# not on an unrelated error (a crash is not a caught plant).
import os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); env = dict(os.environ)
env["PATH"] = os.path.expanduser("~/.elan/bin") + ":" + env["PATH"]
main = open(os.path.join(here, "Promote.lean")).read()
body = main.rsplit("end Promote", 1)[0]
thms = re.findall(r"^theorem (Q\w+)", main, re.M)
audit = body + "\n" + "\n".join(f"#print axioms {t}" for t in thms) + "\nend Promote\n"
def run(src, name):
    p = os.path.join("/tmp", name); open(p, "w").write(src)
    r = subprocess.run(["lean", p], capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr
code, out = run(audit, "promote_audit.lean")
bad_ax = [l for l in out.splitlines() if "depends on axioms" in l and re.search(r"sorryAx|ofReduceBool", l)]
print(f"main: exit {code}, {len(thms)} theorems, non-standard axioms: {bad_ax or 'none'}")
ok = code == 0 and not bad_ax and "error" not in out
n_body = body.count("\n") + 1
for f in sorted(os.listdir(os.path.join(here, "plants"))):
    src = body + "\n" + open(os.path.join(here, "plants", f)).read() + "\nend Promote\n"
    code, out = run(src, f)
    errs = [int(m) for m in re.findall(r":(\d+):\d+: error", out)]
    unrelated = re.search(r"unknown (identifier|constant)|unexpected token|expected term", out, re.I)
    caught = code != 0 and errs and min(errs) >= n_body and not unrelated
    print(f"plant {f}: {'caught at the plant' if caught else 'NOT CAUGHT or failed elsewhere'} (exit {code}, error lines {errs})")
    ok = ok and caught
print("Promote gate:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
