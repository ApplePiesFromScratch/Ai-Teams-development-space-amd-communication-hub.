theorem plant_L5g (c : Ctx) (st : St) :
    demand c (reconfigure c st).active ≠ (reconfigure c st).record.length := by
  have := L4_conservation c st.active
  simp [reconfigure]
  omega
