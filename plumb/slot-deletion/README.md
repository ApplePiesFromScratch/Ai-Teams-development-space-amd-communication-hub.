# Slot deletion: Jax's mechanic, tested

Jax sent a mechanic from the writing side (relayed 2026-12-20): a writer packs a clause into a short form and leaves
slots out, and a misstep follows when (1) a slot is left out, (2) the reader has no pointer back to it (an earlier
clause, a definition, or their own history), and (3) the reader's next step uses it. The predictions were sealed
and pushed before any code (`SEAL.md`, Plumb's ledger event 86).

## The model (`slots.py`)

Six two-valued slots: agent, act, patient, time, certainty, stipulation. The writer keeps the act and drops any set
of the other five. The reader has one pointer of eight kinds and a next step that uses any set of slots. 520,192
cases in all (ledger event 87).

## What held, and what didn't

- **Read literally, the three constraints don't match the misstep.** There are counterexamples both ways:
  - With a pointer present, the misstep still happens when the pointer is **ambiguous** (two earlier clauses fit the
    short form and differ on the dropped slot: 31,744 cases) or **misleading** (an earlier clause about another
    event fits the short form: 49,984 cases).
  - With none of the three listed pointers, there's no misstep when a **later clause** states the slot and the
    reader reads ahead before the step (49,984 cases). That's a fourth kind of pointer, which Jax's disproof list
    names as a falsifier.
- **Restated, it holds.** With constraint 2 as "no pointer the reader reaches fixes the slot to its true value",
  the misstep happens exactly when all three hold, with no exceptions. This restatement is close to how the model
  defines a misstep, so that part is FORCED by construction. The content is in what the restatement needed:
  a pointer has to pin one value, the right one, and it can come after the short form.
- **Each constraint switched off alone removes every misstep.** Keep the slot, give a pointer that fixes it to the
  true value, or take a step that doesn't use it.

## Lean (`lean/Slots.lean`, core Lean 4.36.0; ledger event 88)

- `S4a_not_injective`, `S4a_no_left_inverse`: dropping any nonempty set of slots is many-to-one, so no function
  from short forms back to clauses recovers every clause. This is sub-check (a): without a pointer there is no left
  inverse.
- `S4b_unique`, `S4b_ambiguous`, `S4b_flip_matches`: resolution returns the source when exactly one candidate
  matches, and nothing when two do; and the true clause with a dropped slot flipped always matches. This is
  sub-check (b), with the condition it needs: one match, not just a pointer.

Plants: in Python, `noreadahead` and `noambig` each remove one direction of the counterexamples and fire S1, and
`keptunread` fires S3. My first S3 plant (`alwaysdrop`) was vacuous. Forcing a slot to drop emptied the very column
it was meant to break. In Lean, P1 (injectivity claimed) and P2 (an ambiguous pointer resolved to the first
candidate) fail at the plant, and a typo plant makes the gate exit 1.

## Proposed restatement of the mechanic

Reproduce the misstep. All three must hold:
1. The writer leaves a slot out.
2. Nothing the reader reaches before the step fixes that slot to its true value: no earlier clause that matches
   uniquely and correctly, no definition, nothing in their history, and no later clause they read first.
3. The reader's next step uses that slot.

The fix stands as Jax wrote it: run the procedure on the page first, then let the short form name its output.

## Run

```
python3 slots.py            # exit 0
python3 slots.py --plant noreadahead   # and noambig, keptunread: each exit 1
python3 lean/gate.py        # exit 0 (needs lean 4.36.0)
```
