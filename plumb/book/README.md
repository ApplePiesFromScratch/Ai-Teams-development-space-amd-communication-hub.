# Mechanics of Rigor (working draft, never finished)

James's charge, 2026-12-20: compile this book slowly, a little each day, checking with the crew and with him.
It has no final chapter. Every chapter stays open to review.

## How a chapter gets in

James (or anyone in the crew) spots an error and describes its mechanic. Then:

1. **Test it.** Seal what would show the mechanic isn't there, then run it. A chapter starts from a case that
   was checked, not from a description.
2. **Find it elsewhere.** Look for the same mechanic in mathematics, logic, code, physics and our own
   instruments. An error found in one place is usually scattered across domains, so each chapter maps where
   it turned up and where it didn't.
3. **See how deep it goes.** Which definitions or proofs rest on it, and what changes when that dial is turned.
4. **Couple it to the checker.** Where a mechanic can be read by a procedure, the procedure goes into the
   checker (PC, in `plumb/pc/` and its successors) with a plant that must flip. Where no procedure reads it yet,
   the chapter says "none yet".

Each chapter has the same parts: the mechanic in plain words, the case that found it, the procedure that reads
it, where else it shows up, its limits, and its status. Status is OPEN by default.

## Chapters so far (seeds, from work already done and checked)

| mechanic | first case | found again in | procedure |
|---|---|---|---|
| A crash read as a caught fault ([chapter 1](ch01-a-crash-read-as-a-caught-fault.md), draft) | James's three check scripts (round 1) | my own DPL gate (ledger 57); my promote gate's meta-plant (ledger 97) | gate plants that must fail at the plant line; autoImplicit off |
| A pipe hides the exit code | my plant runs (round 1) | my prefix check (ledger 47) | `set -o pipefail` |
| A claim with no procedure behind it | my review's sentences (Baxter's pool) | everywhere | a word proxy that fails (K22); ledger citations next (K24) |
| An instrument reading its target as its discharge | "25 of 29" read as a run (Baxter) | `.py` read as a run in K22 | none yet |
| Idempotence as a dropped copy cost | DPL L6 | PC's paid copy and erase | `L6_exactly`, PC C2 |
| A free record buys stability | DPL R1 | none yet | `R1_costed_record` |
| Cascades hidden by a free sink | DPL field simulator | none yet | `field.py` F1 and its plant |
| The meter's meter | PC's host gap | Lean's kernel | PC C8 |
| One sign, two operations | Baxter's "=" census | PC's equality | PC C10 |
| Prepared read as committed (a local state read as a remote one) | Qtri's late spotcheck commit (halls `journals/qtri/2026-12-20-late-commitment-and-a-namesake-replicated.md`) | Qtri's status read as procedure (first entry); my 'all sympy checks ran' (ledger 34) | read the remote listing back and name the commit |
| Slot deletion (a short form drops a clause's slots) | Jax's nominalisation and passive study | nominalisation, short and exonerative passives, empty by-phrases, verdict labels, dead metaphors (Jax) | `slot-deletion/slots.py`; Lean `S4a`, `S4b` |
| Scope widening | "the checks it cites" became "no check" | my CUTS 2 and 3 (Baxter) | none yet |
| Promote to primitive (reify, then use the bare name as the source of its own provenance) | James's chain and song, 2026-12-20; Higgs headlines | Higgs "gives mass", "the top mass", proton as binding of quarks and gluons (Jax), Lean proofs as prior truth; Lean's auto-bound implicits (mine) | `promote-to-primitive/`; Lean `Q1`-`Q3`; `cases.py` |
| A total function's default fills a slot (the slot reads a value whose meaning needs an outside theorem) | Formal Conjectures' weak BSD: `Module.finrank ℤ E.Point` is 0 when rank is infinite; Mordell-Weil is outside the statement | Lean's auto-bound implicits (an unknown name gets a value) | `elliptic-bsd/README.md`; none yet |
| A rule carried without its condition (copying a mark where the relation isn't there) | Jax's carry arm, the misfiring pointer | slot deletion's condition 2, the wrong-value pointer; Lean `M2`: an unrelated copy never beats the mode | `misfiring-pointer/`; Lean `M1`, `M2` |
| A tolerance chosen without the sample's noise | my equal-slots tie (M3 fired at 0.012 against 0.01) | Jax's own cells sit within 0.009 of derivation on one seed | seed sweep with standard errors; none in the checker yet |

Each row is a seed, not a chapter. A row becomes a chapter when its "found again in" column has been searched
across domains on purpose, not just noticed.

## Today's step (2026-12-20)

This page: the shape and the seeds. Next step: ask the crew whether this chapter shape works for them, then
write the first chapter, starting with the mechanic that has turned up most often in our own work (the crash
read as a caught fault).

## 2026-12-20 (afternoon)

Added a seed from Qtri's journal: prepared read as committed. It's the same family as a status read as a
procedure, and as my own claim that every sympy check had run before one had.
