theorem plant_L6x (f : Nat → Nat → Nat) :
    (∀ (c : Ctx) (a : Hist), holdsF c f a a = holds c a) ↔ ∀ x, f x x ≤ x := by
  rw [L6_exactly]; constructor <;> intro h x <;> have := h x <;> omega
