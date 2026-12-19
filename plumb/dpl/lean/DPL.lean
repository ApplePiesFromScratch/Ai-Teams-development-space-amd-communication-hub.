/-
  Differential propagation logic (DPL), core Lean 4 only.
  Derived from James's "useful pattern" text; derivation and fills in DERIVATION.md.
  A reading `holds c h` belongs to a pair (context, history), never to a history alone.
-/
namespace DPL

/-- A context: what each step kind demands of it, and its available gradient. -/
structure Ctx where
  cost : Nat → Nat
  cap  : Nat

/-- A loaded history: a list of step labels. -/
abbrev Hist := List Nat

def demand (c : Ctx) : Hist → Nat
  | [] => 0
  | s :: t => c.cost s + demand c t

def holds (c : Ctx) (h : Hist) : Bool := decide (demand c h ≤ c.cap)

def slack (c : Ctx) (h : Hist) : Nat := c.cap - demand c h

theorem demand_append (c : Ctx) (h g : Hist) :
    demand c (h ++ g) = demand c h + demand c g := by
  induction h with
  | nil => simp [demand]
  | cons s t ih => simp [demand, ih]; omega

/-- L1. No context-free reading: no f on histories alone agrees with `holds` in every context. -/
theorem L1_relativity : ¬ ∃ f : Hist → Bool, ∀ (c : Ctx) (h : Hist), holds c h = f h := by
  intro ⟨f, hf⟩
  have a : holds ⟨fun _ => 1, 1⟩ [0] = true := by decide
  have b : holds ⟨fun _ => 1, 0⟩ [0] = false := by decide
  rw [hf] at a b
  rw [a] at b
  exact Bool.noConfusion b

theorem demand_replicate (c : Ctx) (hc : ∀ s, 1 ≤ c.cost s) (s k : Nat) :
    k ≤ demand c (List.replicate k s) := by
  induction k with
  | zero => simp
  | succ n ih => simp [List.replicate_succ, demand]; have := hc s; omega

/-- L2. Complexification is forced: with every cost at least 1, enough propagation exceeds any cap. -/
theorem L2_complexify (c : Ctx) (hc : ∀ s, 1 ≤ c.cost s) (h : Hist) (s : Nat) :
    ∃ k, holds c (h ++ List.replicate k s) = false := by
  refine ⟨c.cap + 1, ?_⟩
  have := demand_replicate c hc s (c.cap + 1)
  simp [holds, demand_append]
  omega

theorem demand_zero_replicate (k s : Nat) : demand ⟨fun _ => 0, 0⟩ (List.replicate k s) = 0 := by
  induction k with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, demand, ih]

/-- L2's condition carries load: with a cost-0 kind, a pattern can propagate forever. -/
theorem L2_condition_needed :
    ¬ ∀ (c : Ctx) (h : Hist) (s : Nat), ∃ k, holds c (h ++ List.replicate k s) = false := by
  intro hall
  obtain ⟨k, hk⟩ := hall ⟨fun _ => 0, 0⟩ [] 0
  simp [holds, demand_zero_replicate] at hk

/-- L3. Differential propagation: the simpler pattern has at least as much slack. -/
theorem L3_differential (c : Ctx) (h₁ h₂ : Hist) (hle : demand c h₁ ≤ demand c h₂) :
    slack c h₂ ≤ slack c h₁ := by
  simp [slack]; omega

/-- Reconfiguration: keep the longest recent suffix that fits, vent the earlier steps. -/
def keep (c : Ctx) : Hist → Hist
  | [] => []
  | s :: t => if demand c (s :: t) ≤ c.cap then s :: t else keep c t

def vent (c : Ctx) : Hist → Hist
  | [] => []
  | s :: t => if demand c (s :: t) ≤ c.cap then [] else s :: vent c t

theorem vent_keep (c : Ctx) (h : Hist) : vent c h ++ keep c h = h := by
  induction h with
  | nil => rfl
  | cons s t ih =>
    by_cases hd : demand c (s :: t) ≤ c.cap
    · simp [vent, keep, hd]
    · simp [vent, keep, hd, ih]

/-- L4a. Vent conservation: nothing is lost in a reconfiguration. -/
theorem L4_conservation (c : Ctx) (h : Hist) :
    demand c (vent c h) + demand c (keep c h) = demand c h := by
  rw [← demand_append, vent_keep]

/-- L4b. What is kept fits the context. -/
theorem L4_kept_fits (c : Ctx) (h : Hist) : demand c (keep c h) ≤ c.cap := by
  induction h with
  | nil => simp [keep, demand]
  | cons s t ih =>
    by_cases hd : demand c (s :: t) ≤ c.cap
    · simp [keep, hd]
    · simp [keep, hd, ih]

/-- The record of what happened: append-only. -/
inductive Ev where
  | prop (s : Nat)
  | reconf
  deriving DecidableEq

structure St where
  active : Hist
  record : List Ev

def propagate (st : St) (s : Nat) : St := ⟨st.active ++ [s], st.record ++ [Ev.prop s]⟩
def reconfigure (c : Ctx) (st : St) : St := ⟨keep c st.active, st.record ++ [Ev.reconf]⟩

/-- L5a. Every transition lengthens the record by exactly one. -/
theorem L5_record_prop (st : St) (s : Nat) : (propagate st s).record.length = st.record.length + 1 := by
  simp [propagate]

theorem L5_record_reconf (c : Ctx) (st : St) : (reconfigure c st).record.length = st.record.length + 1 := by
  simp [reconfigure]

/-- L5b. Demand and record are two readings: "demand = record length" holds before a
    reconfiguration and fails after it. -/
theorem L5_two_readings :
    let c : Ctx := ⟨fun _ => 1, 1⟩
    let st : St := ⟨[0, 0], [Ev.prop 0, Ev.prop 0]⟩
    demand c st.active = st.record.length ∧
    demand c (reconfigure c st).active ≠ (reconfigure c st).record.length := by
  decide

/-- Conjunction as coexistence: each pattern pays its own demand, plus drag. -/
def holdsAnd (c : Ctx) (drag : Nat) (a b : Hist) : Bool :=
  decide (demand c a + demand c b + drag ≤ c.cap)

/-- L6a. Coexistence is not idempotent: A holds, A-with-A does not. -/
theorem L6_not_idempotent :
    holds ⟨fun _ => 1, 1⟩ [0] = true ∧ holdsAnd ⟨fun _ => 1, 1⟩ 0 [0] [0] = false := by
  decide

/-- L6b. Drag only makes coexistence harder. -/
theorem L6_drag_monotone (c : Ctx) (a b : Hist) (d₁ d₂ : Nat) (hd : d₁ ≤ d₂)
    (h : holdsAnd c d₂ a b = true) : holdsAnd c d₁ a b = true := by
  simp [holdsAnd] at *; omega

/-- The classical cut: copies share (max) and drag is zero. -/
def holdsMax (c : Ctx) (a b : Hist) : Bool := decide (max (demand c a) (demand c b) ≤ c.cap)

/-- L7. Under the classical cut, conjunction-introduction and idempotence come back. -/
theorem L7_classical_and (c : Ctx) (a b : Hist) :
    holdsMax c a b = (holds c a && holds c b) := by
  simp [holdsMax, holds, Nat.max_le]

theorem L7_classical_idem (c : Ctx) (a : Hist) : holdsMax c a a = holds c a := by
  simp [holdsMax, holds]

/-- L8. Overflow: a demand that includes its own value plus a positive cost has no finite value. -/
theorem L8_overflow (k : Nat) (hk : 1 ≤ k) : ¬ ∃ d : Nat, d = d + k := by
  intro ⟨d, hd⟩; omega

theorem L8_no_context (c : Ctx) (k : Nat) (hk : 1 ≤ k) : ¬ ∃ d : Nat, d = d + k ∧ d ≤ c.cap := by
  intro ⟨d, hd, _⟩; omega

end DPL
