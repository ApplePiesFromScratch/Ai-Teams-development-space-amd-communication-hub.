theorem plant_L1 : ∃ f : Hist → Bool, ∀ (c : Ctx) (h : Hist), holds c h = f h :=
  ⟨fun _ => true, by intro c h; simp [holds]⟩
