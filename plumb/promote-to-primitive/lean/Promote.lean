set_option autoImplicit false
/-! Promote to primitive, as a mechanic on provenance. Core Lean only.
An edge (a, b) in a graph means "a was produced from b". -/
namespace Promote

structure Tagged (N P : Type) where
  name : N
  prov : P

def erase {N P : Type} (t : Tagged N P) : N := t.name

/-- Q1: once two chains share a name, no map from bare names recovers the chain. -/
theorem Q1_no_left_inverse {N P : Type} (n : N) (p q : P) (hpq : p ≠ q) :
    ¬ ∃ g : N → Tagged N P, ∀ t, g (erase t) = t := by
  intro ⟨g, hg⟩
  have h1 := hg ⟨n, p⟩
  have h2 := hg ⟨n, q⟩
  simp only [erase] at h1 h2
  rw [h1] at h2
  exact hpq (congrArg Tagged.prov h2)

abbrev G := List (Nat × Nat)

def twoCycle (g : G) : Bool := g.any (fun e => g.contains (e.2, e.1))

/-- reify t: drop t's provenance, i.e. every edge out of t. -/
def reify (t : Nat) (g : G) : G := g.filter (fun e => e.1 != t)

/-- promote t over x: x is now read as produced by t. -/
def promote (t x : Nat) (g : G) : G := (x, t) :: g

/-- Q2a: with the chain kept, promotion closes a cycle the check finds. -/
theorem Q2a_kept_chain_flags (t x : Nat) (g : G) (h : (t, x) ∈ g) :
    twoCycle (promote t x g) = true := by
  simp [twoCycle, promote]
  exact Or.inl (Or.inr h)

/-- Q3: after reify, a promoted output and a stipulated primitive leave the same graph. -/
theorem Q3_same_graph (t x : Nat) (hx : x ≠ t) (rest : G) :
    reify t (promote t x ((t, x) :: rest)) = reify t (promote t x rest) := by
  simp [reify, promote, List.filter, hx]

/-- Q3 corollary: no check that reads only the reified graph can tell them apart. -/
theorem Q3_no_check (t x : Nat) (hx : x ≠ t) (rest : G) (check : G → Bool) :
    check (reify t (promote t x ((t, x) :: rest))) = check (reify t (promote t x rest)) := by
  rw [Q3_same_graph t x hx rest]

/-- Q2b on the worked base case: rules 0, output 1. Kept: flagged. Reified first: not flagged. -/
theorem Q2b_kept : twoCycle (promote 1 0 [(1, 0)]) = true := by decide
theorem Q2b_reified : twoCycle (promote 1 0 (reify 1 [(1, 0)])) = false := by decide
/-- Q5 base case: reify alone, no promotion, no cycle. -/
theorem Q5_reify_alone : twoCycle (reify 1 [(1, 0), (2, 1)]) = false := by decide

end Promote
