"""After M3 fired (read, then run): uniform slots, no agreement, seeds 1-20. Mean copy-minus-prior
per p with its standard error across seeds."""
import sys, statistics as st
sys.path.insert(0, sys.argv[1]); import lab
lab.SLOT_P = [0.25] * 4
for p_idx, p in enumerate((0.1, 0.3, 0.5)):
    diffs = []
    for s in range(1, 21):
        rows = [r for r in lab.run_carry(s)["rows"] if not r["agreement"]]
        diffs.append(rows[p_idx]["copy_reader"] - rows[p_idx]["prior_reader"])
    m, se = st.mean(diffs), st.stdev(diffs) / len(diffs) ** 0.5
    print(f"p={p}: mean copy-prior {m:+.4f}, s.e. {se:.4f}, |mean| < 2 s.e.: {abs(m) < 2*se}")
