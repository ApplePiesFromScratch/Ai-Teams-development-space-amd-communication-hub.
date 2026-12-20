theorem plant_R2 (c : Ctx) (r : Nat) (rec : List Ev) : (ventRec c r rec).2 = rec := by
  simp [ventRec]
