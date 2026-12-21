set_option autoImplicit false
/-! Point counts mod p by enumeration, core Lean, decided by the kernel. -/
namespace BSDCounts

def r (c : Int) (p : Nat) : Nat := (c % (p : Int)).toNat

def count (a1 a2 a3 a4 a6 : Int) (p : Nat) : Nat :=
  let b1 := r a1 p; let b2 := r a2 p; let b3 := r a3 p; let b4 := r a4 p; let b6 := r a6 p
  1 + ((List.range p).flatMap fun x => (List.range p).filter fun y =>
    (y*y + b1*x*y + b3*y) % p == (x*x*x + b2*x*x + b4*x + b6) % p).length

def primes30 : List Nat := [2,3,5,7,11,13,17,19,23,29]

def c37 (p : Nat) : Nat := count (0) (0) (1) (-1) (0) p
theorem c37_counts : primes30.map c37 = [5, 7, 8, 9, 17, 16, 18, 20, 22, 24] := by decide
theorem c37_hasse : primes30.all (fun p => decide (((p : Int) + 1 - (c37 p : Int))^2 ≤ 4 * (p : Int))) = true := by decide

def c389 (p : Nat) : Nat := count (0) (1) (1) (-2) (0) p
theorem c389_counts : primes30.map c389 = [5, 6, 9, 13, 16, 17, 24, 15, 28, 36] := by decide
theorem c389_hasse : primes30.all (fun p => decide (((p : Int) + 1 - (c389 p : Int))^2 ≤ 4 * (p : Int))) = true := by decide

end BSDCounts
