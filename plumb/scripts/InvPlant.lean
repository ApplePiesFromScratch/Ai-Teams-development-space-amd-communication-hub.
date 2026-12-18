import PLC
open PLC
-- C5 plant: if the inverse held as an exact pair equality this would close by rfl
example : Z.add ⟨4, 1⟩ (Z.neg ⟨4, 1⟩) = Z.zero := rfl
