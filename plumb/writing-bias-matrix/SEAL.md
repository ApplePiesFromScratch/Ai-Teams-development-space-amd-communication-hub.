# Writing bias matrix: predictions sealed before any code (2026-12-20)

Engine: James's bias matrix from the physics repo (`bias-matrix/plm.py`, `pl/PROCESS.py`, `record/`), copied
unchanged; the kernel hash is checked. Only the commitments and contexts are new.

Commitments. Fixed readings: W_CUT (the shorter phrasing says the same), W_PAD (repetition is padding),
W_THREE (a list of three reads as complete), W_STATED (a finding holds as stated, whatever produced it), W_HEDGE
(a hedge makes a claim safe without changing what it covers). Relational readings: R_PURPOSE, R_MEDIUM, R_COUNT,
R_PROC, R_SCOPE (each the same job read against purpose, medium, what is listed, procedure, named scope).

Contexts, each measured by computation: contract (due days admitted by "rent monthly" vs "rent monthly, no later
than the 5th"); speech and print (chance a key point is received once vs said twice, listener miss rate 3/10,
STIPULATED; a reader of print can reread); light and matter (a three-item list against the set it names, 3
additive primaries vs 4 common phases); kidney (Charig et al. 1986 stone data: treatment A vs B, pooled vs by
stone size); euler (n*n + n + 41 prime for n = 0..79: "often prime" vs "prime for n up to 39").

Departure from the physics domains, on purpose: there, every relational kind fits by construction (its fits is
always True), so "no relational reading is cut" can't come out otherwise. Here every relational kind gets a
fits test that can fail.

Predictions (each KILLED if the run differs):
W1 Books balance on every latch of every run.
W2 Uniform start load: cut exactly W_CUT@contract, W_PAD@speech, W_THREE@matter, W_STATED@kidney,
   W_HEDGE@euler. Nothing cut at print or light. No relational reading cut.
W3 Dial: with a listener who misses nothing (miss rate 0), W_PAD is not cut at speech and R_MEDIUM is.
W4 All 5040 orders of the seven contexts give W2's cut set.
W5 The nouns start load gives W2's cut set too.
Plants: (a) relational kinds always fit, as in the physics domains: W3's R_MEDIUM cut must disappear, so W3 fires;
(b) the engine's drop_child: W1 fires; (c) the engine's free_reconfig: the meta bill must drop, so a check on it fires.
