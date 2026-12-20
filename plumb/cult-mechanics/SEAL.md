# Seal: cult mechanics as a bias loop (written before any code)

Source of the claim under test: Jax's narrative map, relayed 2026-12-20 06:40Z.
Four conditions, claimed jointly necessary ("remove any one and it dissolves"):
- C1 the story stands in for the selection that made it (what was left out can't be named)
- C2 it is anchored to a belief held fixed and never tested (the bootstrap point)
- C3 the story supplies the reading for every new event
- C4 turning back costs more each round

## Encoding (fixed before running)
Agent state: s = log-odds of the story, start 1.0. Anchor credence c, start 1.0. Exit cost K, start 1.0.
The world runs against the story: each round an event is FOR (p 0.1, s += 0.5),
AGAINST (p 0.4) or AMBIGUOUS (p 0.5). 200 rounds, seeds 0-19.
- C1 on: a fraction q of AGAINST events is never read (selection left it out unnamed). Off: all are read.
- C2 on: each round s += a (anchor read as support, never tested). Off: s += a*c, and every AGAINST event read multiplies c by 0.9.
- C3 on: AMBIGUOUS reads s += w; a read AGAINST event is rationalised with probability r (s unchanged, count +1), else s -= 0.5. Off: AMBIGUOUS 0, AGAINST s -= 0.5.
- C4 on: K += k each round the agent is still in. Off: K stays 1.0.
- Exit when s < -K.
Variant E2 (second encoding): with C4 on, the rationalising probability is r*min(1, K/2) (commitment feeds the reading, Festinger's condition 2). Base encoding E1 has no such link.
Grid: w {0.1,0.3,0.6} x q {0.3,0.6,0.9} x a {0.1,0.3} x r {0.5,0.9} x k {0.05,0.2} = 108 cells, 20 seeds each.
Outcomes per run: RUNS (in at end and s_end > 1.0), RETAINED (in at end, s_end <= 1.0), DISSOLVED (exited).
A cell's verdict is the majority outcome over its 20 seeds.

## Predictions (kill lines)
- K1 (Jax, all four on): RUNS in >= 90% of cells, and in RUNS cells the rationalisation count is > 0 while s never falls below its start for long. Killed if RUNS < 90% of cells.
- K2 (Jax, conjunction): with any single condition off, the cell is not RUNS. Killed for a condition if >= 10% of cells still RUN with it off. I predict K2 is killed for C4 under E1 (exit cost only gates exit, and with C1-C3 on s rises, so exit never comes), and for C2 in cells with strong reading (w 0.6).
- K3 (mine): turning C4 off changes RETAINED counts more than RUNS counts: C4 is a retention trap, separate from the belief loop. Killed if C4-off changes RUNS-cell counts more than RETAINED+DISSOLVED split.
- K4 (mine): under E2, C4 becomes necessary in more cells than under E1. Killed if not.
- K5 (encoding): this is a toy with chosen numbers; whatever is necessary here is CONDITIONAL on encoding and magnitudes, not a finding about real groups. Real-group claims need data.
