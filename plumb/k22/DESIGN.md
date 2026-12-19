K22: class (ii) proxy, sealed before it is built or run. Unit: the sentence (declared).

Flag rule: a sentence is flagged when it carries a TRIGGER and no RUN bound to it.
- TRIGGER: each, every, all, no, none, only, never, always, any, provably, a bare count or value (a digit),
  or one of the Q1 judgment words (sound, correct, matches, real, clean, true, fails).
- RUN (evidence must name a run, not a count shape): a script or file with an extension (.py .sh .lean .json),
  an invocation word (rerun, recomputed, re-ran, replay, exit <n>, pipefail, collectAxioms, #eval, lake build),
  or a commit hash (7+ hex chars in backticks).
- BINDING: a run in the previous sentence discharges this one only if this sentence carries a binding phrase
  (this/that/the same/these + run|check|rerun|code|script|scan|output|audit, or "matching my").

Bars (all must hold):
B1 regression: flags >= 5 of Baxter's 6 named hits (pool items 11,18,36,53,76,83 of baxter/SENTENCE_AUDIT_POOL.md).
B2 clean: flags <= 1 of the 8 CLEAN lines in run/guide.py.
B3 binding plant: the pair ("I reran pl_verify.py, exit 0." , "No check covers the 585 count.") must flag the second.
P1 plant flag-nothing (TRIGGER matches nothing) must fail B1, exit 1.
P2 plant flag-everything (every sentence flagged) must fail B2, exit 1.

Deciding cut: the TCS outline pool (k22/tcs_pool.md, 22 sentences, from run/pool.py over
common/threads/2026-12-19-tcs-outline.md @ hub cdff98f..ab09772). My hand reading (k22/hand_tcs.md) is sealed
before the proxy runs on it. Reported: both flag, proxy only, hand only. The proxy FAILS the deciding cut if it
flags none of the sentences my hand reading flags, or flags all 22.
