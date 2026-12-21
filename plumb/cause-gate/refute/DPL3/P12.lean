by
  intro h
  have h0 := h (fun _ _ => 0)
  rw [L6_exactly] at h0
  have := h0.mpr (fun x => Nat.zero_le _) 1
  simp at this
