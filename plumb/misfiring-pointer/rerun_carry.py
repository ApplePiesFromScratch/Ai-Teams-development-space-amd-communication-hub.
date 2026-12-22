"""M3: rerun Jax's carry arm unchanged at seed 7, then with four equally likely slots."""
import sys, json
sys.path.insert(0, sys.argv[1])
import lab
base = lab.run_carry(7)
lab.SLOT_P = [0.25, 0.25, 0.25, 0.25]
uni = lab.run_carry(7)
ok = True
for r in base["rows"]:
    good = abs(r["copy_reader"] - r["derived_copy"]) <= 0.01 and abs(r["prior_reader"] - r["derived_prior"]) <= 0.01
    ok &= good; print("jax  ", r, "within 0.01" if good else "OFF")
for r in uni["rows"]:
    if r["agreement"]: continue
    good = abs(r["copy_reader"] - r["prior_reader"]) <= 0.01
    ok &= good; print("unif ", r, "ties" if good else "DOES NOT TIE")
print("M3:", "HELD" if ok else "FIRED")
