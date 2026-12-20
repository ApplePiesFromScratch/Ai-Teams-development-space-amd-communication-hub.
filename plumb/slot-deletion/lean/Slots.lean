/-
  Slot deletion, core Lean 4. A clause is six two-valued slots. Dropping a set D of slots maps a clause to a
  short form with `none` in each dropped slot. S4a: any nonempty D is many-to-one, so no left inverse exists.
  S4b: resolution against candidates returns the source exactly when one candidate matches.
-/
namespace Slots

abbrev Clause := Bool × Bool × Bool × Bool × Bool × Bool
abbrev Short := Option Bool × Option Bool × Option Bool × Option Bool × Option Bool × Option Bool

def keep (d x : Bool) : Option Bool := if d then none else some x

def drop (D c : Clause) : Short :=
  (keep D.1 c.1, keep D.2.1 c.2.1, keep D.2.2.1 c.2.2.1, keep D.2.2.2.1 c.2.2.2.1,
   keep D.2.2.2.2.1 c.2.2.2.2.1, keep D.2.2.2.2.2 c.2.2.2.2.2)

/-- Flip every dropped slot. -/
def flip (D c : Clause) : Clause :=
  (xor c.1 D.1, xor c.2.1 D.2.1, xor c.2.2.1 D.2.2.1, xor c.2.2.2.1 D.2.2.2.1,
   xor c.2.2.2.2.1 D.2.2.2.2.1, xor c.2.2.2.2.2 D.2.2.2.2.2)

def none6 : Clause := (false, false, false, false, false, false)

theorem drop_flip (D c : Clause) : drop D (flip D c) = drop D c := by
  obtain ⟨d1, d2, d3, d4, d5, d6⟩ := D
  obtain ⟨c1, c2, c3, c4, c5, c6⟩ := c
  cases d1 <;> cases d2 <;> cases d3 <;> cases d4 <;> cases d5 <;> cases d6 <;> simp [drop, flip, keep]

theorem flip_ne (D c : Clause) (hD : D ≠ none6) : flip D c ≠ c := by
  obtain ⟨d1, d2, d3, d4, d5, d6⟩ := D
  obtain ⟨c1, c2, c3, c4, c5, c6⟩ := c
  cases d1 <;> cases d2 <;> cases d3 <;> cases d4 <;> cases d5 <;> cases d6 <;> simp_all [flip, none6]

/-- S4a. Dropping any nonempty set of slots is many-to-one. -/
theorem S4a_not_injective (D : Clause) (hD : D ≠ none6) : ¬ Function.Injective (drop D) := by
  intro hinj
  exact flip_ne D none6 hD (hinj (drop_flip D none6))

/-- S4a. So no reader function from short forms recovers every clause. -/
theorem S4a_no_left_inverse (D : Clause) (hD : D ≠ none6) :
    ¬ ∃ g : Short → Clause, ∀ c, g (drop D c) = c := by
  intro ⟨g, hg⟩
  have h1 := hg (flip D none6)
  rw [drop_flip, hg none6] at h1
  exact flip_ne D none6 hD h1.symm

/-- A candidate matches a short form if it agrees on every kept slot. -/
def fits (D : Clause) (n : Short) (c : Clause) : Bool := decide (drop D c = n)

def resolve (D : Clause) (n : Short) (cands : List Clause) : Option Clause :=
  match cands.filter (fits D n) with
  | [c] => some c
  | _ => none

/-- S4b. With exactly one matching candidate, resolution returns it. -/
theorem S4b_unique (D : Clause) (n : Short) (cands : List Clause) (c : Clause)
    (h : cands.filter (fits D n) = [c]) : resolve D n cands = some c := by
  simp [resolve, h]

/-- S4b. With two or more matching candidates, resolution returns nothing. -/
theorem S4b_ambiguous (D : Clause) (n : Short) (cands : List Clause) (a b : Clause) (rest : List Clause)
    (h : cands.filter (fits D n) = a :: b :: rest) : resolve D n cands = none := by
  simp [resolve, h]

/-- The ambiguous pointer of the enumeration: the true clause and one flipped on a dropped slot both match. -/
theorem S4b_flip_matches (D c : Clause) : fits D (drop D c) (flip D c) = true := by
  simp [fits, drop_flip]

end Slots
