theorem plant_tried_is_all : ∀ f : Nat → Bool, survivesOn f 0 [0, 1, 2] = true → ∀ r, f r = f 0 := by intro f h r; simp [survivesOn] at h; omega
