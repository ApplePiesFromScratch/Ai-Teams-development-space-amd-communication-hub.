theorem helper_false : 1 = 2 := by omega
theorem plant_true (n : Nat) : n + 0 = n := by exact Nat.lt_irrefl n
