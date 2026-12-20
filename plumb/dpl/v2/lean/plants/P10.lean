theorem plant_R1 (c : Ctx) (ts : List (Option Nat)) (st : St)
    (hn : c.cap + 1 ≤ ts.length) : holdsR c 0 (run c ts st) = false := by
  have hl := run_record c ts st
  simp [holdsR]; omega
