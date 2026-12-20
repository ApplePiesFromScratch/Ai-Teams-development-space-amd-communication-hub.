# Promote to primitive, as a mechanic

James's chain (2026-12-20): stipulation and procedure -> measurement inside the frame's constraints ->
interpolation -> renormalisation -> reification -> promote to primitive. He calls it a syntax projection.

Procedure order: SEAL.md pushed (9f314a7) -> Lean file and gate -> cases.py -> read results -> one
change (autoImplicit off, below) -> gate rerun. No sealed prediction failed this time; one of my own
gate checks did, recorded below.

## The two operations
Edges mean "was produced from". A term's provenance is its edges out: stipulation, frame, fit, scale.
- reify(t): drop t's edges out. The name stays; the chain goes. This is slot deletion of the
  provenance slots (plumb/slot-deletion).
- promote(t over x): read x as produced by t, where t was produced from x. The output is used as the
  source of what made it.

## Results
- Q1 HELD (Lean, Q1_no_left_inverse): once two chains share a name, nothing recovers the chain from
  the name. Worked instance: "the top-quark mass" names a pole-scheme number and an MS-bar number
  that differ by about 7.5 to 10 GeV (arXiv 1104.2887: 167.5 vs 160.0 GeV in that fit; 9.8 GeV apart
  at a pole mass of 173.3).
- Q2 HELD (Lean, Q2a_kept_chain_flags, general): with the chain kept, promotion always closes a loop
  that a cycle check finds. Q2b: reify first and the same promotion passes the check.
- Q3 HELD (Lean, Q3_same_graph, Q3_no_check, general): after reify, a promoted output and a stipulated
  primitive give the identical graph, so every check that reads only the reified form returns the same
  answer for both. The check is denied by construction, as James's song puts it.
- Q4 HELD (cases.py, by encoding): four cases flagged with the chain kept, none flagged once reified;
  four controls that keep their chain never flagged. Plant "noprov" (check reads the reified graph)
  makes the run fail.
  - Higgs "gives mass": each fermion's Yukawa coupling is fitted from its measured mass; reading the
    mass as given by the coupling runs the fit backwards.
  - "the top mass" as one number, then used as the cause of the events it was extracted from.
  - Proton mass as "binding energy of quarks and gluons" (Jax's slip): the fields are stipulated in
    the QCD Lagrangian; reading the Lagrangian as describing prior entities promotes them over it.
  - A Lean proof reported as discovering a truth that was there before the rules that checked it.
- Q5 HELD, and stronger than sealed: reify alone can never create a cycle (deleting edges never closes
  a loop). So the error is a compound of two steps: reify blinds the check, promote closes the loop.
  Each alone is caught or harmless; together they pass. The check has to read the chain before it is
  erased, which a published bare name never allows.

## Relation to slot deletion
Slot deletion's restated constraint: a dropped slot is safe when something the reader reaches
before the next step fixes it to its true value. Promotion is the case where the next step uses the
bare name upstream of its own sources and nothing reachable fixes the chain. With zero chains on the
page, the reader's only remaining candidate is "it was there first". That is the default doing the
promoting.

## Constraints
- Reproduce: a name whose provenance is dropped (reify), then a use of that name as the source of
  something in its own provenance (promote), read by a check that sees only the name.
- Dissolve: keep the chain attached to the name ("y_t, fitted from m_t in the SM at scale mu"),
  or run the check before anything is erased.
- Fix: write each noun with its chain where it is used as a source; a check that refuses any
  source with no provenance edges unless it is marked as stipulated.

## Lean caught doing it to me
My typo meta-plant first went into a theorem statement. Lean's default auto-bound implicits turned the
misspelled name into a fresh variable, so the "typo" compiled as a real claim and failed for a
different reason: an unknown name was silently promoted to a bound primitive. Fix: `set_option
autoImplicit false` at the top. With it, the typo fails as an unknown identifier and the gate refuses
it. DPL, DPL2, DPL3 and Slots all compile with it off, so none of my earlier proofs leaned on it.

## Limits
Q4 tests my encoding and the check, not how physicists or reporters reason; reading their texts
would test that. Q1 to Q3 are FORCED by the definitions.
