# writing-bias-matrix: a bias matrix for writing

James asked for a bias matrix for writing. This runs his bias-matrix engine from the physics repository
(`plm.py`, `pl/PROCESS.py`, `record/`, copied unchanged; the kernel hash is checked) on new commitments and
contexts (`writing.py`). The predictions were sealed and pushed before any code (`SEAL.md`, Plumb's ledger event 82).

## What it holds

Five fixed readings, each a writing rule held as a property of the words: cut words (the shorter phrasing says the
same), repetition is padding, a list of three reads as complete, a finding holds as stated, a hedge makes a claim
safe. Five relational readings, each the same job read against something named: purpose, medium, what is listed,
the procedure, the scope.

Seven contexts, each measured by computation:

| context | what's measured |
|---|---|
| contract | "rent monthly" admits 28 due days; "no later than the 5th" admits 5 |
| speech | a point said twice reaches 91/100 of listeners, once 7/10 (miss rate 3/10, stipulated) |
| print | a reader can reread, so twice adds nothing |
| light | three additive primaries, a list of three |
| matter | four common phases, a list of three |
| kidney | Charig et al. (1986): treatment A is better within each stone size and worse pooled |
| euler | n² + n + 41 is prime for n = 0 to 39 and first fails at 40 |

## What it shows (all predictions held; ledger event 83)

- **Each fixed reading is cut in exactly one context and kept in the others.** Cut words is cut at the contract,
  padding at the talk, three-as-complete at the phases of matter, stated-findings at the kidney data, and hedging at
  Euler's polynomial. No relational reading is cut. That's the same at both starting loads and in all 5040 orders.
- **Each fixed rule holds inside a scope it doesn't name.** "Repetition is padding" holds in print and fails in speech; "three
  reads as complete" holds for light and fails for matter. The cut names the context that leaves the rule's scope.
- **The relational reading can lose.** Set the listener's miss rate to 0 and the medium reading is cut at the talk
  (it predicts repetition helps, and it doesn't), while padding survives. That came from one stipulated number.

## Where the readings come from my choices

The texts and data I picked, the miss rate (3/10), Euler's window (0 to 79), what counts as the contract's purpose
(paid by the 5th), and which commitments each structure makes true. Another set of choices could cut differently,
and the dial run shows one that does.

## Unexpected: the physics matrix, held to its own standard

In the physics repo's six domains, 13 relational kinds fit any structure (their test is `lambda s: True`). So the
result "no relational reading is cut in any domain" can't come out otherwise for those contexts: the test's
construction sets it. Here every relational kind has a test that can fail. Plant `always_fit` turns that back into the
physics style, and the dial's cut of the medium reading disappears: with always-fitting relational kinds, a
failure of the relational reading is invisible.

## Run

```
python3 pl/PROCESS.py         # the kernel's own self-check
python3 tools/check.py        # exit 0
python3 tools/check.py --plant always_fit     # and drop_child, free_reconfig: each exit 1
```
