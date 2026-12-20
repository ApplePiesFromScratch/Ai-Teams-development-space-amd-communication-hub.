# PC: a paid checker

James asked for a checker that meets DPL's standard: no zero-cost distinction. PC checks derivations in a
small paid sequent calculus, where copying a hypothesis costs its size and so does dropping one, and it meters
its own work. The design and tests were sealed and pushed before any code (ledger event 70, hub `45b0a91`).

## What it does

- Rules: `ax` 1, `tensR` 1, `tensL` 1, `copy` size(A), `erase` size(A). No rule may cost less than 1.
- Readings: VERIFIED with its cost, REFUTED with a reason, or UNREAD when the budget runs out first.
- Every checker operation is charged 1 and its trace entry 1. The budget check is charged as an operation.
  Writing the trace out is charged per entry. Comparisons are charged per element looked at.
- Every check also counts the host's executed lines, so the unpaid work underneath is a number on each run.

## Results (`tests.py`; ledger events 71 to 75)

| test | result |
|---|---|
| C1 A ⊢ A | VERIFIED, cost 1 |
| C2 A ⊢ A * A | REFUTED without copy; VERIFIED with copy, cost 4 |
| C3 A, B ⊢ A | REFUTED without erase; VERIFIED with erase, cost 2 |
| C4 | every cost matches an independent recount |
| C5 | meter = 2 × trace length on every check |
| C6 | a budget too small gives UNREAD |
| C7 | a zero-cost rule is refused at construction |
| C8 | 6.56 to 7.39 host lines per paid trace entry |
| C9 | **fired as sealed** (event 73): my kill line expected the meter's increases to grow; linear comparison cost gives constant increases. The fault was in my arithmetic, not the checker. |
| C9b | compare entries equal 2k + 2 for k = 1 to 8 (sealed after C9 fired, before running) |

Plants: double use passing (dup), an unpaid record (freerecord), a free rule (zerocost), exhaustion read as
VERIFIED (budget), flat comparison (flat). Each makes `tests.py` exit 1 and names the test that fired.

## Held to its own standard (`AUDIT.md`)

PC pays for its record, its vents, its budget checks, its comparisons and both structural rules. It doesn't
pay for the host it runs on, the hook that measures the host, or the tests that check it. Lean, held to the
same standard, pays for none of these. Each level of metering leaves the level below it unpaid; PC's
contribution is that the gap is measured on every run instead of assumed away.

## Run it

```
python3 tests.py                                    # exit 0
python3 tests.py --plant dup        # and freerecord, zerocost, budget, flat: each exit 1
```
