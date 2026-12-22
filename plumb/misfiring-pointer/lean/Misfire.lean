set_option autoImplicit false
/-! Jax's misfiring pointer and the reference-change test. Core Lean only.
Probabilities are scaled to whole numbers out of N. -/
namespace Misfire

/-- M1: copy accuracy (N-p)a + pq beats the prior's N q iff a > q (for p < N). -/
theorem M1_gain_iff (N p a q : Nat) (hp : p < N) :
    N * q < (N - p) * a + p * q ↔ q < a := by
  have hsplit : N * q = (N - p) * q + p * q := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hp)]
  rw [hsplit, Nat.add_lt_add_iff_right]
  exact Nat.mul_lt_mul_left (Nat.sub_pos_of_lt hp)

/-- M1: it ties exactly when a = q. -/
theorem M1_tie_iff (N p a q : Nat) (hp : p < N) :
    (N - p) * a + p * q = N * q ↔ a = q := by
  have hsplit : N * q = (N - p) * q + p * q := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hp)]
  rw [hsplit, Nat.add_right_cancel_iff]
  constructor
  · exact Nat.eq_of_mul_eq_mul_left (Nat.sub_pos_of_lt hp)
  · intro h; rw [h]

/-- M1: the loss (N-p)(q-a) is largest where the least is deleted. -/
theorem M1_loss_antitone (N a q p₁ p₂ : Nat) (h : p₁ ≤ p₂) :
    (N - p₂) * (q - a) ≤ (N - p₁) * (q - a) :=
  Nat.mul_le_mul_right _ (Nat.sub_le_sub_left h N)

def sumsq (ws : List Nat) : Nat := (ws.map fun w => w * w).sum

/-- M2: with no relation, the copy rule's hit rate is the collision sum, which never exceeds the
mode's. Scaled: sum w_i^2 <= max * sum w_i whenever every weight is at most max. -/
theorem M2_collision_le_mode (m : Nat) : ∀ ws : List Nat, (∀ w ∈ ws, w ≤ m) →
    sumsq ws ≤ m * ws.sum
  | [], _ => by simp [sumsq]
  | w :: ws, h => by
    have hw : w ≤ m := h w (by simp)
    have ih := M2_collision_le_mode m ws (fun x hx => h x (by simp [hx]))
    simp only [sumsq, List.map_cons, List.sum_cons] at ih ⊢
    rw [Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right w hw) ih


theorem sq_eq_iff (w m : Nat) (_hw : w ≤ m) : w * w = m * w ↔ w = 0 ∨ w = m := by
  constructor
  · intro h
    cases Nat.eq_zero_or_pos w with
    | inl h0 => exact Or.inl h0
    | inr hp => exact Or.inr (Nat.eq_of_mul_eq_mul_right hp h)
  · rintro (h | h) <;> simp [h]

/-- M2 tie: the rule ties the prior exactly when every weight is 0 or the maximum,
i.e. every used slot is equally likely. -/
theorem M2_tie_iff (m : Nat) : ∀ ws : List Nat, (∀ w ∈ ws, w ≤ m) →
    (sumsq ws = m * ws.sum ↔ ∀ w ∈ ws, w = 0 ∨ w = m)
  | [], _ => by simp [sumsq]
  | w :: ws, h => by
    have hw : w ≤ m := h w (by simp)
    have hrest : ∀ x ∈ ws, x ≤ m := fun x hx => h x (by simp [hx])
    have ih := M2_tie_iff m ws hrest
    have hle := M2_collision_le_mode m ws hrest
    have hww : w * w ≤ m * w := Nat.mul_le_mul_right w hw
    simp only [sumsq, List.map_cons, List.sum_cons, List.mem_cons, forall_eq_or_imp] at ih hle ⊢
    rw [Nat.mul_add]
    constructor
    · intro heq
      have h1 : w * w = m * w := by omega
      have h2 : (ws.map fun w => w * w).sum = m * ws.sum := by omega
      exact ⟨(sq_eq_iff w m hw).mp h1, ih.mp h2⟩
    · rintro ⟨h1, h2⟩
      rw [(sq_eq_iff w m hw).mpr h1, ih.mpr h2]

/-- M2 on Jax's weights 4:3:2:1 (0.4/0.3/0.2/0.1): 30 < 40, the rule loses. -/
theorem M2_jax_strict : sumsq [4, 3, 2, 1] < 4 * [4, 3, 2, 1].sum := by decide
/-- M2 on four equal weights: the rule ties the prior. -/
theorem M2_uniform_tie : sumsq [1, 1, 1, 1] = 1 * [1, 1, 1, 1].sum := by decide

def survivesOn {R : Type} (f : R → Bool) (r₀ : R) (tried : List R) : Bool :=
  tried.all (fun r => f r == f r₀)

/-- M4a: surviving every reference tried does not mean surviving every reference. -/
theorem M4_tried_is_not_all :
    ∃ f : Nat → Bool, survivesOn f 0 [0, 1, 2] = true ∧ ¬ ∀ r, f r = f 0 :=
  ⟨fun r => decide (r < 3), by decide, fun h => absurd (h 3) (by decide)⟩

/-- M4b: surviving every reference is exactly having a reference slot that does nothing. -/
theorem M4_survives_all_iff_idle {R : Type} (f : R → Bool) (r₀ : R) :
    (∀ r, f r = f r₀) ↔ ∃ b, ∀ r, f r = b :=
  ⟨fun h => ⟨f r₀, h⟩, fun ⟨b, hb⟩ r => by rw [hb r, hb r₀]⟩

end Misfire
