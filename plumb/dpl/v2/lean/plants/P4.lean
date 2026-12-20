theorem plant_L4 (c : Ctx) (h : Hist) : demand c (keep c h) = demand c h := by
  rw [← L4_conservation c h]; omega
