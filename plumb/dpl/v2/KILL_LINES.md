# DPL v2: breaking v1 at Z1 and Z2, sealed before any code or proof (2026-12-20)

Break 1, the costed record (Lean, core 4.36.0). The record costs r per entry against the same cap.
R1. With r >= 1 and a record that never leaves, every state reached after cap + 1 transitions fails to hold,
    whatever the transitions were. (Stability in v1 rests on Z1.)
    Plant: r = 0. The same claim must fail, with a counterexample proved.
R2. Venting the record: a reconfiguration that keeps only the last floor(cap / r) record entries and vents
    the rest outward. Conservation: vented record ++ kept record = record before. Bound: kept record length
    <= cap / r. Plant: a record reconfiguration that drops the vented entries must fail conservation.
KILLED if R1 or R2 fails to compile as stated, or a plant compiles.

Break 2, the shared field (simulator, seeds 1..20, sealed). Vented demand stays in a shared field and lowers
every pattern's available gradient (cap minus field load over N) until absorbed at rate a per tick.
F1. Burstiness: the Fano factor (variance over mean) of reconfigurations per tick is larger with slow
    absorption (a = 0.05) than with instant absorption (a = 1.0) in at least 18 of 20 seeds.
F2. Coupling carries it: with slow absorption but the field not lowering anyone's gradient (the plant), the
    Fano factor is no larger than with instant absorption in at least 10 of 20 seeds; so the check of F1
    run on the plant must fire, exit 1.
KILLED if F1 fails, or the F2 plant leaves F1 passing.
