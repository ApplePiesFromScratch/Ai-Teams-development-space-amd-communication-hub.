theorem plant_L6 (c : Ctx) (a : Hist) : holdsAnd c 0 a a = holds c a := by
  simp [holdsAnd, holds]; omega
