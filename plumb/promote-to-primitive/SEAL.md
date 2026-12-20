# Seal: James's promotion chain as a mechanic (written before any code)

Chain (James, 2026-12-20 18:08Z): stipulation and procedure -> measurement inside the frame's
constraints -> interpolation -> renormalisation -> reification -> promote to primitive.
He calls it a syntax projection.

## Encoding
A term carries a provenance chain: the stipulations, frame, interpolation and scale that produced it.
Dependency graph: an edge t -> x means "t was produced from x".
- reify(t): erase t's provenance; t keeps only its name, so its outgoing edges vanish.
- promote(t, x): add an edge x -> t, "x is produced by / explained by t", for some x that t was produced from.
Slot deletion (tested earlier, hub plumb/slot-deletion) is reify alone.

## Predictions (kill lines)
- Q1 (Lean, FORCED): erasing provenance has no left inverse once two chains share a name.
- Q2 (Lean, FORCED): with provenance kept, promote(t, x) after t -> x closes a 2-cycle that a cycle
  check finds; with provenance erased first, the same promote leaves no 2-cycle through t.
- Q3 (Lean, FORCED): after erasure, the graph of a promoted output equals the graph of a stipulated
  primitive with the same name and the same downstream edge, so every check that reads only the
  erased graph returns the same answer for both. ("The check is denied by construction.")
- Q4 (code, by encoding): over hand-encoded cases (Higgs "gives mass", "the top-quark mass",
  proton mass as "binding energy of quarks and gluons", a Lean proof reported as truth about a
  prior reality, plus controls that keep their chain), the cycle check on full-provenance graphs flags
  every promotion and no control; on erased graphs it flags none. Killed if a control is flagged,
  a promotion escapes the full-graph check, or any erased graph is flagged.
- Q5 (mine, about the relation): reify alone produces no cycle; the error mechanic needs reify AND a
  later use of the bare name upstream of its own sources. Killed if some case errs with reify alone.
- Q6 (encoding): Q4 and Q5 hold by how I encode cases; they test the encoding and the check, not how
  physicists or reporters reason. Whether real texts do this needs reading the texts.
