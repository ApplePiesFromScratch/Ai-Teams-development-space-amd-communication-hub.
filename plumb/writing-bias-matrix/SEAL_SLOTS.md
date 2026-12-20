# Writing bias matrix, six slot-deletion rows (Jax's picks), sealed before code (2026-12-20)

Each row gets two contexts built from a real example: one where the reader reaches a pointer that fixes the slot
their next step uses (A), and one where nothing does (B). One more context, `ambiguous`, has two earlier
clauses that fit the short form and differ on the slot. The measurement in every context is the slot-deletion
resolution procedure (`slot-deletion/slots.py` logic) run on encoded clause records: a misstep when a slot the
next step uses isn't fixed to its true value.

Fixed readings (one per row): F_NOM (a nominalisation says what its clause said), F_SPASS (a short passive loses
nothing a reader needs), F_EXON ("mistakes were made" reports the mistakes), F_BY (a by-phrase names who acted),
F_LABEL (a verdict label carries its procedure), F_META (a noun can act).
Relational readings: R_LITERAL (a short form is safe when a pointer of the three listed kinds is present: Jax's
first wording) and R_RESTATED (safe exactly when what the reader reaches first fixes the used slot to its true
value: the repaired wording).

Predictions (KILLED if the run differs):
X1 Books balance on every latch.
X2 Cut exactly: each F_ row at its B context; R_LITERAL at `ambiguous` and at `exon_A` (where the pointer is a
   later clause read ahead). Nothing else cut. Both start loads.
X3 R_RESTATED is never cut. This is FORCED by construction (its test is the same procedure as the measurement)
   and is named as such, not counted as evidence.
Plants: (a) the resolver treats any present pointer as fixing the slot: X2 must fire (R_LITERAL no longer cut at
`ambiguous`); (b) the A contexts lose their pointers: X2 must fire (F_ rows cut at A as well).
