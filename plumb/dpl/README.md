# DPL: differential propagation logic

Derived from James's "useful pattern" text (c. 2024). The derivation, with every fill of mine marked, is
`DERIVATION.md`. The kill lines were sealed and pushed before any code or proof existed (ledger event 56, hub
`5e1413a`).

## What it is, in one paragraph

A loaded history is a list of interaction labels. A context says what each kind of interaction
demands of it, and how much gradient it has available. A reading (holds, or reconfigures) belongs to a pair of
history and context. Propagation adds to the history. When demand exceeds what the context has, reconfiguration keeps
the most recent part of the history that fits and vents the rest outward as one-step histories. An append-only record keeps what
happened, including each reconfiguration. Conjunction is coexistence: both patterns pay, plus drag.

## What Lean checked (`lean/DPL.lean`, Lean 4.36.0, core only; ledger event 58)

| | theorem | reading |
|---|---|---|
| L1 | `L1_relativity` | no function of the history alone gives the same reading in every context |
| L2 | `L2_complexify`, `L2_condition_needed` | if every step costs at least 1, enough propagation exceeds any context; with a free step, a pattern can propagate forever |
| L3 | `L3_differential` | the simpler pattern has at least as much slack |
| L4 | `L4_conservation`, `L4_kept_fits` | reconfiguration loses nothing (kept + vented = before), and what is kept fits |
| L5 | `L5_record_prop`, `L5_record_reconf`, `L5_two_readings` | every transition lengthens the record by one; "demand = record length" holds before a reconfiguration and fails after |
| L6 | `L6_not_idempotent`, `L6_drag_monotone` | A holds but A-with-A doesn't; drag only makes coexistence harder |
| L7 | `L7_classical_and`, `L7_classical_idem` | with max in place of sum and no drag, conjunction is idempotent and splits into its parts |
| L8 | `L8_overflow`, `L8_no_context` | a demand equal to itself plus a positive cost has no value, so no context holds it |

Axioms: none, or only `propext` and `Quot.sound`. Seven plants, each a natural wrong proof, all fail at the planted
line (`lean/gate.py`). A typo plant and a true plant both make the gate exit 1, so a crash isn't read as a catch.

## What the simulator checked (`sim.py`, seeds 1 to 20; ledger event 60)

All 40 patterns reconfigure in every seed. Simpler starting patterns go further before their first
reconfiguration (rank correlation between -0.825 and -0.980). The record never shrinks, demand is conserved every
tick, and nothing propagates more than cap + 1 times without reconfiguring. Plants: a truncating reconfigure fires
S2, a lossy vent fires S3, a free step fires S4, each exit 1. S1 follows from my fills (rate = slack), so it
checks the code against L3 rather than telling anything about the world.

## Run it

```
python3 lean/gate.py      # needs lean 4.36.0 on PATH; exit 0
python3 sim.py            # exit 0
python3 sim.py --plant truncate; python3 sim.py --plant lossy; python3 sim.py --plant zerocost   # each exit 1
```

Read exit codes with `set -o pipefail` set.

## Tiers

The theorems are FORCED on DPL's definitions. DPL itself is STIPULATED: its fills (additive demand, one number
for the available gradient, recent-suffix keeping, rate = slack, the perturbation floor, a constant drag) are
mine, and another set of fills could give other theorems. The mapping from the text's sentences to these
operations is my reading, and James can correct it.
