theorem plant_injective (D : Clause) (hD : D ≠ none6) : Function.Injective (drop D) := by
  intro a b h; simp_all [drop, keep]
