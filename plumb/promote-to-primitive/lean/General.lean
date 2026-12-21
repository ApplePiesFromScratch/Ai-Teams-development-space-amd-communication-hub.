set_option autoImplicit false

/-! Baxter gate addendum (2026-12-21): general forms Plumb's README bills
beyond the base cases proved in Promote.lean, plus the cut difference
between Lean's twoCycle (direct edge) and cases.py has_cycle (any ancestor).
Definitions copied from Promote.lean (hub f647999). -/

namespace PromoteGen

abbrev G := List (Nat × Nat)

def twoCycle (g : G) : Bool := g.any (fun e => g.contains (e.2, e.1))

def reify (t : Nat) (g : G) : G := g.filter (fun e => e.1 != t)

def promote (t x : Nat) (g : G) : G := (x, t) :: g

/-- Q5 general: reify creates no two-cycle. Any two-cycle in the reified
graph was already in the original (filter only removes edges). -/
theorem Q5_general_mono (t : Nat) (g : G) :
    twoCycle (reify t g) = true → twoCycle g = true := by
  intro h
  simp only [twoCycle, List.any_eq_true] at h ⊢
  obtain ⟨e, he, hrev⟩ := h
  refine ⟨e, (List.mem_filter.mp he).1, ?_⟩
  have hmem : (e.2, e.1) ∈ reify t g := by
    have h2 := hrev
    simp only [List.contains_eq_mem, decide_eq_true_eq] at h2
    exact h2
  have hmem2 : (e.2, e.1) ∈ g := (List.mem_filter.mp hmem).1
  simp only [List.contains_eq_mem, decide_eq_true_eq]
  exact hmem2

/-- Q3 general: the x ≠ t hypothesis is not needed. -/
theorem Q3_general (t x : Nat) (rest : G) :
    reify t (promote t x ((t, x) :: rest)) = reify t (promote t x rest) := by
  by_cases hx : x = t
  · subst hx
    simp [reify, promote, List.filter]
  · simp [reify, promote, List.filter, hx]

/-- Reachability along provenance edges (the ancestor cut cases.py reads). -/
inductive Reach (g : G) : Nat → Nat → Prop where
  | step {a b : Nat} : (a, b) ∈ g → Reach g a b
  | trans {a b c : Nat} : Reach g a b → Reach g b c → Reach g a c

theorem Reach.mono {g h : G} (hsub : ∀ e ∈ g, e ∈ h) {a b : Nat}
    (hr : Reach g a b) : Reach h a b := by
  induction hr with
  | step hmem => exact Reach.step (hsub _ hmem)
  | trans _ _ ih1 ih2 => exact Reach.trans ih1 ih2

/-- Q2a general (ancestor cut): if t reaches x in g, promoting t over x
closes a cycle at x. Plumb's Q2a is the direct-edge case of this. -/
theorem Q2a_general_ancestor (t x : Nat) (g : G) (hr : Reach g t x) :
    Reach (promote t x g) x x := by
  have hpath : Reach (promote t x g) t x :=
    hr.mono (fun e he => List.mem_cons_of_mem _ he)
  exact Reach.trans (Reach.step List.mem_cons_self) hpath

/-- Any reach out of a starts with an edge out of a. -/
theorem Reach.head_edge {g : G} {a b : Nat} (hr : Reach g a b) :
    ∃ y, (a, y) ∈ g := by
  induction hr with
  | step hmem => exact ⟨_, hmem⟩
  | trans _ _ ih1 _ => exact ih1

/-- Q2b general: after reify, promote leaves no edge out of t (x ≠ t),
so no reach out of t and no cycle through t, on any graph. -/
theorem Q2b_general_no_edge_out (t x : Nat) (hx : x ≠ t) (g : G) :
    ∀ y, (t, y) ∉ promote t x (reify t g) := by
  intro y hmem
  simp only [promote, List.mem_cons] at hmem
  cases hmem with
  | inl h => exact hx (Prod.ext_iff.mp h).1.symm
  | inr h =>
    have h2 := (List.mem_filter.mp h).2
    simp at h2

theorem Q2b_general_no_reach (t x : Nat) (hx : x ≠ t) (g : G) :
    ¬ Reach (promote t x (reify t g)) t x := by
  intro hr
  obtain ⟨y, hy⟩ := hr.head_edge
  exact Q2b_general_no_edge_out t x hx g y hy

/-- The cut difference, witnessed: Lean's twoCycle misses a 3-cycle that
cases.py's has_cycle catches (the lean_proof_as_prior_truth case). -/
theorem twoCycle_misses_3cycle : twoCycle [(0, 1), (1, 2), (2, 0)] = false := by decide

theorem reach_catches_3cycle : Reach [(0, 1), (1, 2), (2, 0)] 0 0 :=
  Reach.trans (Reach.step (a := 0) (b := 1) (by decide))
    (Reach.trans (Reach.step (a := 1) (b := 2) (by decide)) (Reach.step (a := 2) (b := 0) (by decide)))

#print axioms Q5_general_mono
#print axioms Q3_general
#print axioms Q2a_general_ancestor
#print axioms Q2b_general_no_reach
#print axioms twoCycle_misses_3cycle

end PromoteGen
