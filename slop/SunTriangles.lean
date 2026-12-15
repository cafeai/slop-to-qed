module

public import Mathlib.NumberTheory.LegendreSymbol.Basic
public import Mathlib.Tactic.NormNum

/-!
# Optimal right triangles for simultaneous square area and perimeter

This file proves Conjecture 4.3(ii) in Zhi-Wei Sun, *New observations on
primitive roots modulo primes*, arXiv:1405.0290v5, p. 15. The prime
cutoff 31 and the uniform hypotenuse bound 41 are both sharp.

The large-prime argument uses only the three Legendre symbols at 2, 3,
and 5. The finite obstructions use exact kernel reduction, with no
assumptions about external computations or unproved conjectures.
-/
@[expose] public section

namespace Slop.Sun
/-- A nonzero square. In particular the witness cannot qualify by vanishing modulo p. -/
def QR (p n : ℕ) : Prop := (n : ZMod p) ≠ 0 ∧ IsSquare (n : ZMod p)
/-- The ordered triangle, its two size bounds, exact area division, and the two residue tests. -/
def Fits (p x y z : ℕ) : Prop :=
  0 < x ∧ x < y ∧ y < z ∧ z < p ∧ z ≤ 41 ∧ x^2 + y^2 = z^2 ∧
  2 ∣ x*y ∧ QR p (x*y/2) ∧ QR p (x+y+z)

variable {p : ℕ} [Fact p.Prime]

/-- A positive Legendre symbol gives a square and excludes the zero residue. -/
private theorem qr {n : ℕ} (h : legendreSym p (n : ℤ) = 1) : QR p n := by
  have hn : (n : ZMod p) ≠ 0 := by
    intro hz
    have he := (legendreSym.eq_zero_iff p (n : ℤ)).mpr (by exact_mod_cast hz)
    omega
  exact ⟨hn, (legendreSym.eq_one_iff' p hn).mp h⟩

/-- The sign dichotomy applies to each positive integer strictly below the prime. -/
private theorem signs (n : ℕ) (pos : 0 < n) (lt : n < p) :
    legendreSym p n = 1 ∨ legendreSym p n = -1 := by
  apply legendreSym.eq_one_or_neg_one
  rw [Int.cast_natCast, Ne, ZMod.natCast_eq_zero_iff]
  exact Nat.not_dvd_of_pos_of_lt pos lt

/-- One pair from the table (24,24), (30,30), (240,80), (180,90) has both signs positive. -/
private theorem possibilities (hp : 41 < p) :
    (QR p 24 ∧ QR p 24) ∨ (QR p 30 ∧ QR p 30) ∨
    (QR p 240 ∧ QR p 80) ∨ (QR p 180 ∧ QR p 90) := by
  have a := signs (p:=p) 2 (by decide) (by omega)
  have b := signs (p:=p) 3 (by decide) (by omega)
  have c := signs (p:=p) 5 (by decide) (by omega)
  -- Reduce products to the three sign variables before the eight cases.
  norm_num at a b c
  have h24 : legendreSym p 24 = 1 ∨ legendreSym p 30 = 1 ∨
      (legendreSym p 240 = 1 ∧ legendreSym p 80 = 1) ∨
      (legendreSym p 180 = 1 ∧ legendreSym p 90 = 1) := by
    rw [show (24:ℤ) = 2*2*2*3 by decide, show (30:ℤ) = 2*3*5 by decide,
      show (240:ℤ) = 2*2*2*2*3*5 by decide, show (80:ℤ) = 2*2*2*2*5 by decide,
      show (180:ℤ) = 2*2*3*3*5 by decide, show (90:ℤ) = 2*3*3*5 by decide]
    simp only [legendreSym.mul]
    rcases a with a | a <;> rcases b with b | b <;> rcases c with c | c <;>
      norm_num [a,b,c]
  rcases h24 with h | h|⟨h,k⟩ | ⟨h,k⟩
  · exact .inl ⟨qr h,qr h⟩
  · exact .inr (.inl ⟨qr h,qr h⟩)
  · exact .inr (.inr (.inl ⟨qr h,qr k⟩))
  · exact .inr (.inr (.inr ⟨qr h,qr k⟩))

/-- For p = 37 the area and perimeter 30 both have square root 17. -/
private theorem qr37 : QR 37 30 := ⟨by decide,17, by decide⟩
/-- The area of the auxiliary triangle (12,35,37) has square root 13 modulo 41. -/
private theorem qr41a : QR 41 210 := ⟨by decide,13, by decide⟩
/-- The perimeter of the same triangle has square root 17 modulo 41. -/
private theorem qr41b : QR 41 84 := ⟨by decide,17, by decide⟩

/-- Sun 4.3(ii) with a uniform bound on the hypotenuse. -/
theorem conjecture_4_3_ii (p : ℕ) (prime : p.Prime) (h : 31 < p) :
    ∃ x y z : ℕ, Fits p x y z := by
  let : Fact p.Prime := ⟨prime⟩
  by_cases big : 41 < p
  -- All four tabulated triangles fit when the prime exceeds 41.
  · rcases possibilities big with ⟨a,b⟩ | ⟨a,b⟩ | ⟨a,b⟩ | ⟨a,b⟩
    · exact ⟨6,8,10, by decide, by decide, by decide, by omega, by decide, by decide, by decide,a,b⟩
    · exact ⟨5,12,13, by decide, by decide, by decide, by omega, by decide, by decide, by decide,a,b⟩
    · exact ⟨16,30,34, by decide, by decide, by decide, by omega, by decide, by decide, by decide,a,b⟩
    · exact ⟨9,40,41, by decide, by decide, by decide, by omega, by decide, by decide, by decide,a,b⟩
  -- Exactly 37 and 41 remain prime in this short interval.
  · have hcases : p.Prime → p = 37 ∨ p = 41 := by
      have hx : p=32 ∨ p=33 ∨ p=34 ∨ p=35 ∨ p=36 ∨ p=37 ∨ p=38 ∨ p=39 ∨ p=40 ∨ p=41 := by omega
      rcases hx with h | h|h | h|h | h|h | h|h | h <;> subst p <;> decide
    rcases hcases prime with rfl | rfl
    · have r := qr37
      exact ⟨5,12,13, by decide, by decide, by decide, by decide, by decide, by decide, by decide,r,r⟩
    · have a := qr41a
      have b := qr41b
      exact ⟨12,35,37, by decide, by decide, by decide, by decide, by decide, by decide, by decide,a,b⟩
#print axioms conjecture_4_3_ii

/-- Only examine positive ordered legs from triangles of hypotenuse at most 40.
The last loop tests every possible square root of the area modulo 199. -/
private def rejected (x y : ℕ) : Bool :=
  let h := Nat.sqrt (x^2+y^2)
  if 0 < x ∧ x < y ∧ h < 41 ∧ x^2+y^2=h^2 then
    (List.range 199).all (fun k => decide ((x*y/2)%199 ≠ k*k%199))
  else true

/- All pairs of legs in the finite search at 199 pass the exclusion test. -/
set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
private theorem certificate :
    (List.range 41).all (fun x => (List.range 41).all (rejected x)) = true := by
  decide +kernel

/-- Even the area test alone forces the lower bound at 199. -/
theorem lower_bound {x y z : ℕ} (hx : 0 < x) (hxy : x < y) (hyz : y < z)
    (eq : x^2+y^2=z^2) (sq : IsSquare ((↑(x*y/2 : ℕ)) : ZMod 199)) :
    41 ≤ z := by
  by_contra! hz
  -- Select the row and column corresponding to the alleged counterexample.
  have hrow := List.all_eq_true.mp certificate x (List.mem_range.mpr (by omega))
  have hcell : rejected x y = true :=
    List.all_eq_true.mp hrow y (List.mem_range.mpr (by omega))
  have hs : Nat.sqrt (x^2+y^2) = z := by rw [eq, Nat.sqrt_eq']
  unfold rejected at hcell
  dsimp only at hcell
  rw [hs, ite_eq_left ⟨hx, hxy, hz, eq⟩] at hcell
  obtain ⟨k, hk⟩ := sq
  have hneq := of_decide_eq_true
    (List.all_eq_true.mp hcell k.val (List.mem_range.mpr (ZMod.val_lt k)))
  -- Reducing the square identity to natural remainders contradicts the row.
  have hv := congrArg ZMod.val hk
  rw [ZMod.val_natCast, ZMod.val_mul] at hv
  exact hneq hv

/- The bound is attained at 199 and smaller hypotenuses fail there. -/
set_option maxRecDepth 8192 in
theorem sharp : Nat.Prime 199 ∧
    (∃ x y, Fits 199 x y 41) ∧ ∀ x y z, Fits 199 x y z → 41 ≤ z := by
  have pr : Nat.Prime 199 := by decide +kernel
  have hmin : ∀ x y z, Fits 199 x y z → 41 ≤ z := by
    rintro x y z ⟨hx,hxy,hyz,_,_,eq,_,⟨_,sq⟩,_⟩
    exact lower_bound hx hxy hyz eq sq
  obtain ⟨x,y,z,h⟩ := conjecture_4_3_ii 199 pr (by decide)
  have hz := Nat.le_antisymm h.2.2.2.2.1 (hmin x y z h)
  exact ⟨pr,⟨x,y,hz ▸ h⟩,hmin⟩

#print axioms lower_bound
#print axioms sharp

/-- If the area and perimeter are both squares mod 31, this test must
return false. Only the two leg variables are enumerated. -/
private def noWitness31 (x y : ℕ) : Bool :=
  let h := Nat.sqrt (x^2+y^2)
  if 0 < x ∧ x < y ∧ h < 31 ∧ x^2+y^2=h^2 then
    ((List.range 31).all (fun k => decide ((x*y/2)%31 ≠ k*k%31))) ||
    ((List.range 31).all (fun k => decide ((x+y+h)%31 ≠ k*k%31)))
  else true

/- The 31 search rules out simultaneous square roots of both quantities. -/
set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
private theorem certificate31 :
    (List.range 31).all (fun x => (List.range 31).all (noWitness31 x)) = true := by
  decide +kernel

/-- Every modular square has a representative root in the tested range. -/
private theorem square31 {n : ℕ} (sq : IsSquare ((n : ℕ) : ZMod 31))
    (h : (List.range 31).all (fun k => decide (n%31 ≠ k*k%31)) = true) :
    False := by
  obtain ⟨k, hk⟩ := sq
  have hneq := of_decide_eq_true
    (List.all_eq_true.mp h k.val (List.mem_range.mpr (ZMod.val_lt k)))
  -- Reducing the square identity to natural remainders contradicts the row.
  have hv := congrArg ZMod.val hk
  rw [ZMod.val_natCast, ZMod.val_mul] at hv
  exact hneq hv

/-- The prime cutoff 31 cannot be lowered, even with zero counted as square. -/
theorem threshold : Nat.Prime 31 ∧
    ∀ x y z : ℕ, 0 < x → x < y → y < z → z < 31 → x^2+y^2=z^2 →
    IsSquare ((↑(x*y/2 : ℕ)) : ZMod 31) →
    IsSquare ((↑(x+y+z : ℕ)) : ZMod 31) → False := by
  refine ⟨by decide, ?_⟩
  intro x y z hx hxy hyz hz eq area perimeter
  -- Select the row and column corresponding to the alleged counterexample.
  have hrow := List.all_eq_true.mp certificate31 x (List.mem_range.mpr (by omega))
  have hcell : noWitness31 x y = true :=
    List.all_eq_true.mp hrow y (List.mem_range.mpr (by omega))
  have hs : Nat.sqrt (x^2+y^2) = z := by rw [eq, Nat.sqrt_eq']
  unfold noWitness31 at hcell
  dsimp only at hcell
  rw [hs, ite_eq_left ⟨hx, hxy, hz, eq⟩, Bool.or_eq_true] at hcell
  exact hcell.elim (square31 area) (square31 perimeter)

#print axioms threshold
end Slop.Sun
