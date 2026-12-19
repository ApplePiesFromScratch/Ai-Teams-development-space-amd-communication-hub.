theorem plant_L2 (c : Ctx) (h : Hist) (s : Nat) : ∃ k, holds c (h ++ List.replicate k s) = false :=
  ⟨c.cap + 1, by have := demand_replicate c (by intro s; omega) s (c.cap + 1); simp [holds, demand_append]; omega⟩
