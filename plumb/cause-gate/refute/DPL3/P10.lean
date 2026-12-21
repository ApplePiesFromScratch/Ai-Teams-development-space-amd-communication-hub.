by intro h; have := h ⟨fun _ => 1, 0⟩ [none] ⟨[], []⟩ (by decide); revert this; decide
