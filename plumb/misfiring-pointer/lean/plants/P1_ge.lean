theorem plant_ge : ∀ (N p a q : Nat), p < N → (N * q < (N - p) * a + p * q ↔ q ≤ a) := by intro N p a q hp; rw [M1_gain_iff N p a q hp]; omega
