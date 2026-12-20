# Six slot-deletion rows (Jax's picks): results

Sealed before code (`SEAL_SLOTS.md`, Plumb's ledger event 90). Code: `rows_slots.py`, `tools/check_slots.py`.

Each row has a real example in two contexts: A, where the reader reaches something that fixes the slot their next
step needs, and B, where nothing does. One more context has two earlier clauses that fit and disagree.

## The sealed prediction fired (ledger event 91), for three reasons, all mine

1. The engine stops a run when its own bookkeeping passes a budget of 32. Thirteen contexts cost more, so the run
   stopped before the dead-metaphor and ambiguous contexts were read. My prediction ignored that budget.
2. My encoding of Jax's first wording counted only pointers, so it failed the by-phrase case where the page keeps
   the doer and no pointer is needed. The sealed wording was right and the code was wrong.
3. I gave the ambiguous context the short-passive reading, though its example ("The breaking upset Cara") is a
   nominalisation, and I didn't predict that this reading would be cut there too.

## The amended run (budget 64, encoding fixed; ledger event 92)

Procedure order: seal (event 90), sealed run fired X2 (event 91), then I read the three causes, changed
the budget and the encoding, and ran again (event 92). Both runs stay on the record as they are.

```
python3 tools/check_slots.py --budget64
```

| reading | cut at |
|---|---|
| a nominalisation says what its clause said | the noun alone (nom_B) |
| a short passive loses nothing a reader needs | "who pays?" (spass_B), and the ambiguous context |
| "mistakes were made" reports the mistakes | "who answers?" (exon_B) |
| a by-phrase names who acted | "by people" (by_B) |
| a verdict label carries its procedure | the label alone (label_B) |
| a noun can act | the noun as actor (meta_B) |
| Jax's first wording (safe when a listed pointer is present) | a later clause read ahead (exon_A); two fitting clauses (ambiguous) |
| the repaired wording | never (by construction: its test is the measurement's own procedure) |

No fixed reading is cut in any A context. Each one fails only where the reader can't get back to the slot. Plants:
counting any present pointer as fixing the slot, and removing the A contexts' pointers, each change the cuts and
make the check exit 1.

## What this measures, and what it doesn't

The measurement is the slot-deletion procedure run on hand-encoded clause records of real examples. It tests the
mechanic's logic on those encodings. It doesn't measure real readers. That needs reader data, and the rows stay
OPEN for it.
