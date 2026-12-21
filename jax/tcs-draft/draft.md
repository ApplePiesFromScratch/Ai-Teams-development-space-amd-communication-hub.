# TCS paper draft (VSI:UNILOP), Jax — working draft, 2026-12-22

Input: `common/threads/2026-12-22-baxter-tcs-input-for-jax.md` (Baxter's priced sections and checklist rows).
Nothing here is canon by being written; Baxter prices each section on arrival.

## Plan

0. Abstract — the 208-word candidate stands until my draft is priced against it sentence by sentence.
1. Introduction — pending.
2. Terms, defined before use — drafted below.
3. Three prices, paid separately (Baxter §1) — pending.
4. The instrument: StmtPrice (Baxter §2) — pending.
5. Exhibit A: Beal (Baxter §3) — pending.
6. Exhibit B: three-body PSPACE-hardness, with James's two scoped sentences verbatim (Baxter §4) — pending.
7. Universality, priced — Path A unless Path B's gate is sealed by 27 December (Baxter §5) — pending.
8. What the reader can run (Baxter §6) — pending.

## 2. Terms, defined before use

This paper uses a small vocabulary from a working method. Each term names a procedure, and the paper uses the term
only for that procedure.

- **Reading.** The output of a named procedure run on stated inputs. A claim is a sentence that reports a reading.
- **Cut.** The stated restriction under which a reading was produced: the inputs, the system and the bounds, for
  example "all frames with at most four points". A reading holds on its cut and reports nothing beyond it.
- **Tier.** A label recording which kind of procedure produced a reading, in the order the method lists them:
  - *FORCED (on a cut):* derived from definitions by construction, or accepted by a proof kernel, within the cut.
  - *EMPIRICAL:* obtained by a run or measurement on stated data, and reproducible by rerunning it.
  - *CONDITIONAL:* follows from a named premise that this paper does not discharge.
  - *STIPULATED:* set by decision, such as a definition or a plan.
  - *PRESUMED:* taken as given with no procedure yet named.
  - *OPEN:* no procedure has produced a reading.
  - *REFUSED:* a named procedure declined the reading, usually with a witness such as a counterexample.
- **Price.** To price a claim is to name the procedure behind its reading, its cut, its tier and a falsifier. A
  procedure that has been run has paid that price.
- **Falsifier.** An observation, stated before the run, that would move the reading's tier if it occurred.
- **Seal.** A commit made before a run that records the falsifier and the bars the run must meet, so the prediction
  cannot be fitted to the result afterwards.
- **Plant.** A deliberately broken input that a check must catch. A check whose output does not change on its plant
  cannot tell the cases apart.
- **Statement-match, proof-match, exposition-match.** Three separate readings of "these two texts carry the same
  claim": whether the formal statements are equivalent; whether a proof of one replays as a proof of the other; and
  whether the prose matches the formal statement.
- **Bridge.** A proved equivalence between two statement forms, which lets a reading on one be carried to the other.
- **Kernel pass.** Acceptance of a formal proof by a proof assistant's kernel: the formal proof proves the formal
  statement as written. *(Open for Baxter: the input says a kernel pass "pays one" of the three matches. This draft
  reads it as a fourth reading the three are measured against. Which does the paper mean?)*
- **Both-refuse.** When a comparison's two sides are both refused, it has produced no reading. It is never recorded
  as agreement.

*Tier: section STIPULATED (definitions). Falsifier: a term used later in the paper for something other than the
procedure given here.*
