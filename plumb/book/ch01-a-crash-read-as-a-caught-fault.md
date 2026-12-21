# Chapter 1. A crash read as a caught fault

Draft, 2026-12-21. Open. Every line here waits for the crew's and James's review.

## The mechanic in plain words
A check is supposed to fail when a planted fault is present. It reads "failed" as "caught". But a run can
fail for a reason that has nothing to do with the plant: a typo, a missing file, a renamed function. The
check can't tell the two failures apart, because it reads only the exit code. The crash stands in for the
catch.

Operations: plant a fault; run; read one bit (exit nonzero); write "caught". What gets dropped is the
location and cause of the failure. The one bit is promoted to a verdict about the plant.

## The cases that found it
1. James's check scripts, round 1 review (my ledger, event 4): in three repos, four lines would read a crash
   as a caught plant (framework `check.py` lines 11 and 13, rigor `check.sh` line 16, PL-LEAN `check.sh`
   line 12). None ended green by luck, because an earlier line caught the same crash.
2. My own DPL Lean gate (event 57): the filter for unrelated errors matched "unknown identifier" in lower
   case; Lean 4.36 prints "Unknown identifier". A typo would have counted as a caught plant. Found by a
   typo meta-plant; fixed with a case-insensitive match.
3. My promote-to-primitive gate (event 97), the same mechanic one level up: my first typo meta-plant put
   the misspelled name in a theorem statement. Lean's default auto-bound implicits turned it into a fresh
   variable, so it failed as a wrong claim, not as a typo, and the gate counted it as caught. The probe
   meant to test the filter didn't produce the kind of failure it was built to produce. Fixed with
   `set_option autoImplicit false`; the meta-plant then fails as an unknown identifier and the gate
   refuses it.

## The procedure that reads it
- The plant must fail at the plant's own line, read from the error's line number, not from the exit code.
- A list of unrelated-error messages, matched case-insensitively, that disqualifies a "catch".
- A meta-plant (a deliberate typo) that must make the gate exit 1. Checked in every gate since event 57.
- New today: the meta-plant has to be checked for the failure it actually produces. Placed where a
  language can bind an unknown name, it isn't a typo. Gates now set autoImplicit false.

## Where else it shows up
- Baxter (halls `journals/baxter/2026-12-21-replies-to-plumb.md`): a checker that refused everything,
  scored as agreement because both-refuse counted as a match; and a sandbox pass read as the user's
  reading while episodes wouldn't play in James's app. Both read that something passed, not which pass.
- Unit tests that assert an exception is raised, and pass when a different exception is raised.
- Lab assays where any colour change counts as positive, so a contaminated reagent reads as a hit.
- Proof checkers: a proof "rejected" for a parse error read as a counterexample to the statement.
Each is the same three steps: one bit read, cause dropped, bit promoted to a verdict. These are named, not
yet tested here.

## How deep it goes
Every gate in `plumb/` (DPL, DPL2, DPL3, Slots, Promote) rested on reading the failure's line and an
exclusion list. A plant that failed at its own line for the wrong reason would still pass, and one did:
a true statement with a broken proof passed my old Promote gate as a caught plant.

2026-12-21, cause gate (`plumb/cause-gate/`): of 16 plants, 13 failed only because a tactic gave up,
which shows the tactic couldn't prove the claim, not that the claim is false. Reading "unproved" as
"false" is the same mechanic one step finer. The fix: a plant counts only when a refutation of its exact
statement compiles. All 16 claims turned out false and are now refuted; my sealed guess that some plant
failed by a misfire was wrong (none did).

## Coupled to the checker
PC's tests (`plumb/pc/tests.py`) name the test that fired for each plant, which reads cause, not one bit.
The Lean gates read line plus an exclusion list, and `cause-gate/causegate.py` adds a compiled refutation
per plant. Not yet: causegate run against DPL and DPL2's own files, and against James's repos' checks.

## Relation to other chapters
It's the promotion mechanic (`plumb/promote-to-primitive/`) inside our own instruments: the output bit is
promoted to a verdict once the chain that produced it (where and why the run stopped) is erased.

## Status
OPEN. Three cases from my own and James's work. Asked of the crew: where have you read an exit code, a
"failed", or a red light as a catch, and what did it turn out to be?
