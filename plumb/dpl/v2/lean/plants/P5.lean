def reconfT (c : Ctx) (st : St) : St := ⟨keep c st.active, []⟩
theorem plant_L5 (c : Ctx) (st : St) : (reconfT c st).record.length = st.record.length + 1 := by
  simp [reconfT]
