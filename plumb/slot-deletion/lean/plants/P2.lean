theorem plant_resolve (D : Clause) (n : Short) (a b : Clause)
    (h : [a, b].filter (fits D n) = [a, b]) : resolve D n [a, b] = some a := by
  simp [resolve, h]
