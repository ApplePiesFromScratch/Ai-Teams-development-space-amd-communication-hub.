theorem plant_inverse : ∃ g : Nat → Tagged Nat Bool, ∀ t, g (erase t) = t := ⟨fun n => ⟨n, true⟩, fun t => by cases t; rfl⟩
