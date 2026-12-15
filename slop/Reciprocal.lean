module

public import Mathlib.RingTheory.ZMod.UnitsCyclic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Tactic.Ring

/-!
# Simultaneous primitive lifts of reciprocal expressions

For an odd prime `p`, choose a nonzero residue `x` and a finite family of
maps `z ↦ a*z + b/z` with integer coefficients. Suppose each image at `x`
has order `p-1` and each derivative there is nonzero. At least `p-r` of the
`p` lifts modulo `p²` work at *every* positive power of `p`, where `r` is
the number of maps.

The proof uses the exact order of a principal unit in Mathlib. It avoids
choosing a generator of any multiplicative group. The signed case starts from an explicit
primitive residue at which the chosen expression is also primitive.
-/

@[expose] public section

namespace Slop.Reciprocal

/-- A primitive root is a unit whose multiplicative order is Euler's totient. -/
def Primitive {m : ℕ} (z : ZMod m) : Prop :=
  IsUnit z ∧ orderOf z = Nat.totient m

/-- The value of an integral reciprocal expression, evaluated in its residue ring. -/
def eval (c : ℤ × ℤ) {m : ℕ} (z : ZMod m) : ZMod m :=
  c.1 * z + c.2 * z⁻¹

variable {p : ℕ} [Fact p.Prime]

/-- Reduction detects units at every positive prime power. -/
theorem unit_of_reduction {k : ℕ} (hk : 0 < k)
    (π : ZMod (p ^ k) →+* ZMod p) {z : ZMod (p ^ k)} (hz : π z ≠ 0) : IsUnit z := by
  have h : (z.val : ZMod p) ≠ 0 := by
    simpa only [map_natCast] using
      (show π (z.val : ZMod (p ^ k)) ≠ 0 by rwa [ZMod.natCast_zmod_val])
  have hu := (ZMod.isUnit_natCast_iff_not_dvd_pow (Fact.out : p.Prime) hk).mpr
    (mt (ZMod.natCast_eq_zero_iff z.val p).mpr h)
  rwa [ZMod.natCast_zmod_val] at hu

/-- A unit reducing to one modulo `p` but not modulo `p²` has the full
principal-unit order at the given level. -/
private theorem principal_order (hp2 : p ≠ 2) (n : ℕ)
    (π : ZMod (p ^ (n+1)) →+* ZMod p)
    (ρ : ZMod (p ^ (n+1)) →+* ZMod (p^2)) (z : ZMod (p ^ (n+1)))
    (hz : π z = 1) (hz₂ : ρ z ≠ 1) : orderOf z = p ^ n := by
  -- Read off an integer coefficient of p from the canonical representative of z-1.
  have hzero : (((z-1).val : ℕ) : ZMod p) = 0 := by
    rw [← map_natCast π (z-1).val, ZMod.natCast_zmod_val, map_sub, hz, map_one, sub_self]
  obtain ⟨a, ha⟩ := (ZMod.natCast_eq_zero_iff _ _).mp hzero
  have hform : z = 1 + (p : ZMod (p ^ (n+1))) * (a : ℤ) := by
    have h := ZMod.natCast_zmod_val (z-1)
    rw [ha, Nat.cast_mul] at h
    rw [Int.cast_natCast, h, add_sub_cancel]
  -- The second reduction detects exactly the requirement that this coefficient be a unit.
  have hau : ¬ (p : ℤ) ∣ (a : ℤ) := by
    intro hd
    obtain ⟨b,hb⟩ := hd
    apply hz₂
    rw [hform, hb, map_add, map_one, map_mul, map_natCast, map_intCast,
      Int.cast_mul, Int.cast_natCast, ← mul_assoc, ← sq, ← Nat.cast_pow,
      ZMod.natCast_self, zero_mul, add_zero]
  rw [hform]
  exact ZMod.orderOf_one_add_mul_prime Fact.out hp2 _ hau n

/-- A primitive residue gives a primitive element upstairs if its Fermat
power is not one at the second level. -/
theorem primitive_of_second_level (hp2 : p ≠ 2) (n : ℕ)
    (π : ZMod (p ^ (n+1)) →+* ZMod p)
    (ρ : ZMod (p ^ (n+1)) →+* ZMod (p^2)) (z : ZMod (p ^ (n+1)))
    (hz : Primitive (π z)) (hz₂ : (ρ z)^(p-1) ≠ 1) : Primitive z := by
  have hp : p.Prime := Fact.out
  have hord : orderOf (π z) = p - 1 := hz.2.trans (Nat.totient_prime hp)
  -- The order downstairs divides the order upstairs. The Fermat power supplies the rest.
  have hd : p - 1 ∣ orderOf z := hord ▸ orderOf_map_dvd π.toMonoidHom z
  have hk := principal_order hp2 n π ρ (z^(p-1))
    (by rw [map_pow, ← hord, pow_orderOf_eq_one]) (by rwa [map_pow])
  have hpos : p - 1 ≠ 0 := by have := hp.two_le; omega
  rw [orderOf_pow_of_dvd hpos hd] at hk
  refine ⟨unit_of_reduction (by omega) π hz.1.ne_zero, ?_⟩
  rw [Nat.totient_prime_pow_succ hp, ← hk, Nat.div_mul_cancel hd]

/-- A residue modulo `p` has at most one lift whose Fermat power is one
modulo `p²`. A nontrivial quotient of two would have order `p`. -/
theorem exceptional_unique (hp2 : p ≠ 2)
    (π : ZMod (p^2) →+* ZMod p) {z w : ZMod (p^2)}
    (h : π z = π w) (h₀ : π w ≠ 0) (hz : z^(p-1) = 1) (hw : w^(p-1) = 1) :
    z = w := by
  have hu := unit_of_reduction (by decide) π h₀
  have h1 := ZMod.mul_inv_of_unit w hu
  have hm : π (z*w⁻¹) = 1 := by rw [map_mul, h, ← map_mul, h1, map_one]
  have hi : (w⁻¹)^(p-1) = 1 := by
    simpa only [mul_pow, hw, one_mul, one_pow] using congrArg (· ^ (p-1)) h1
  by_contra hne
  have hne' : z*w⁻¹ ≠ 1 := by
    intro he
    apply hne
    calc
      z = z * (w⁻¹ * w) := by rw [ZMod.inv_mul_of_unit w hu, mul_one]
      _ = w := by rw [← mul_assoc, he, one_mul]
  -- The principal-unit order p would divide p-1.
  have ho := principal_order hp2 1 π (RingHom.id _) (z*w⁻¹) hm hne'
  have hd : orderOf (z*w⁻¹) ∣ p-1 := orderOf_dvd_of_pow_eq_one (by rw [mul_pow, hz, hi, one_mul])
  rw [ho, pow_one] at hd
  have hp := (Fact.out : p.Prime).two_le
  have := Nat.le_of_dvd (by omega) hd
  omega

/-- Inversion on units commutes with reduction. The explicit unit
condition matters because these are rings, not necessarily fields. -/
private theorem map_eval {M N : ℕ} (π : ZMod M →+* ZMod N)
    (c : ℤ × ℤ) {z : ZMod M} (hu : IsUnit z) :
    π (eval c z) = eval c (π z) := by
  have hi : π (z⁻¹) = (π z)⁻¹ := by
    apply Eq.symm
    apply ZMod.inv_eq_of_mul_eq_one
    rw [← map_mul, ZMod.mul_inv_of_unit z hu, map_one]
  rw [eval, map_add, map_mul, map_mul, map_intCast, map_intCast, hi, eval]

/-- Multiplying by both denominators exposes the unit factor of a
difference in a single residue class. -/
private theorem eval_injective (π : ZMod (p^2) →+* ZMod p)
    (x : ZMod p) (hx : x ≠ 0) (c : ℤ × ℤ) (hd : c.1 * x^2 ≠ (c.2 : ZMod p))
    {z w : ZMod (p^2)} (hz : π z = x) (hw : π w = x)
    (he : eval c z = eval c w) : z = w := by
  -- The following factor reduces to the numerator of the derivative.
  have hu : IsUnit (c.1 * (z*w) - c.2) := by
    apply unit_of_reduction (by decide) π
    rw [map_sub, map_mul, map_intCast, map_mul, map_intCast, hz, hw, ← sq]
    exact sub_ne_zero.mpr hd
  -- Clear denominators before subtracting, so no inverse of a nonunit is used.
  have haux (u v : ZMod (p^2)) (h : π u = x) :
      eval c u * (u*v) = (c.1 : ZMod (p^2)) * u*(u*v) + (c.2 : ZMod (p^2)) * v := by
    have hunit := unit_of_reduction (by decide) π (show π u ≠ 0 from h ▸ hx)
    rw [eval, add_mul, mul_assoc (c.2 : ZMod (p^2)) u⁻¹, ← mul_assoc u⁻¹,
      ZMod.inv_mul_of_unit u hunit, one_mul]
  have hzw :
      (c.1 : ZMod (p^2)) * z * (z*w) + (c.2 : ZMod (p^2)) * w =
      (c.1 : ZMod (p^2)) * w * (w*z) + (c.2 : ZMod (p^2)) * z := by
    rw [← haux z w hz, ← haux w z hw, he, mul_comm z w]
  apply hu.mul_right_cancel
  calc
    z * ((c.1 : ZMod (p^2)) * (z*w) - c.2) =
        ((c.1 : ZMod (p^2)) * z * (z*w) + (c.2 : ZMod (p^2)) * w)
          - (c.2 : ZMod (p^2)) * (z+w) := by ring
    _ = w * ((c.1 : ZMod (p^2)) * (z*w)-c.2) := by rw [hzw]; ring

/-- Digit `t` picks a canonical representative of a lift of `x`. -/
def lift (x : ZMod p) (t : Fin p) : ℕ := x.val + t.val * p

/-- Representatives are confined to a single interval of length `p²`. -/
theorem lift_lt (x : ZMod p) (t : Fin p) : lift x t < p^2 := by
  calc
    lift x t < p + t.val * p := Nat.add_lt_add_right (ZMod.val_lt x) _
    _ = (t.val + 1) * p := by ring
    _ ≤ p^2 := by rw [sq]; exact Nat.mul_le_mul_right p t.isLt

/-- Distinct chosen digits give distinct residues at level two. -/
theorem lift_injective (x : ZMod p) :
    Function.Injective (fun t : Fin p => (lift x t : ZMod (p^2))) := by
  intro s t h
  have h' := congrArg ZMod.val h
  simp only [ZMod.val_natCast_of_lt (lift_lt _ _)] at h'
  exact Fin.ext (Nat.eq_of_mul_eq_mul_right (Fact.out : p.Prime).pos (Nat.add_left_cancel h'))

/-- Every representative reduces to its prescribed residue. -/
theorem lift_mod (x : ZMod p) (t : Fin p) : (lift x t : ZMod p) = x := by
  rw [lift, Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, mul_zero, add_zero,
    ZMod.natCast_zmod_val]

/-- The admissible coefficients are those with a primitive image and
nonzero derivative. Multiplication by the square of `x` clears denominators. -/
def Admissible (x : ZMod p) (c : ℤ × ℤ) : Prop :=
  Primitive (eval c x) ∧ c.1 * x^2 ≠ (c.2 : ZMod p)

/-- A bad digit makes the second-level Fermat power equal to one. -/
private def bad (x : ZMod p) (c : ℤ × ℤ) : Finset (Fin p) := by
  classical
  exact Finset.univ.filter (fun t => eval c (lift x t : ZMod (p^2)) ^ (p-1) = 1)

/-- The singularity exclusion makes each individual obstruction a singleton
at most, without requiring the obstructions for different maps to be disjoint. -/
private theorem bad_card (hp2 : p ≠ 2) {x : ZMod p} (hx : x ≠ 0)
    {c : ℤ × ℤ} (hc : Admissible x c) : (bad x c).card ≤ 1 := by
  let π : ZMod (p^2) →+* ZMod p := ZMod.castHom (dvd_pow_self _ (by decide)) _
  have hred (t : Fin p) : π (lift x t : ZMod (p^2)) = x := by
    rw [map_natCast, lift_mod]
  have hm (t : Fin p) : π (eval c (lift x t : ZMod (p^2))) = eval c x := by
    rw [map_eval π c (unit_of_reduction (by decide) π (show
      π (lift x t : ZMod (p^2)) ≠ 0 by rwa [hred])), hred]
  apply Finset.card_le_one.mpr
  intro s hs t ht
  apply lift_injective x
  -- Uniqueness of the output first, then injectivity on this particular fibre.
  apply eval_injective π x hx c hc.2 (hred s) (hred t)
  exact exceptional_unique hp2 π ((hm s).trans (hm t).symm)
    (by rw [hm]; exact hc.1.1.ne_zero)
    (Finset.mem_filter.mp hs).2 (Finset.mem_filter.mp ht).2

/-- One second-level test suffices for the entire sequence of powers.
No choice of a new digit is made as the exponent increases. -/
private theorem all_powers (hp2 : p ≠ 2) {x : ZMod p} (hx : x ≠ 0)
    {c : ℤ × ℤ} (hc : Admissible x c) {t : Fin p} (ht : t ∉ bad x c)
    (k : ℕ) (hk : 0 < k) : Primitive (eval c (lift x t : ZMod (p^k))) := by
  have he : eval c (lift x t : ZMod (p^2)) ^ (p-1) ≠ 1 := by
    intro h
    exact ht (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
  match k with
  | 0 => omega
  | 1 => rw [pow_one, lift_mod]; exact hc.1
  | n+2 =>
    let π : ZMod (p^(n+2)) →+* ZMod p := ZMod.castHom (dvd_pow_self _ (by omega)) _
    let ρ : ZMod (p^(n+2)) →+* ZMod (p^2) :=
      ZMod.castHom (pow_dvd_pow p (show 2 ≤ n+2 by omega)) _
    have hu : IsUnit (lift x t : ZMod (p^(n+2))) := by
      apply unit_of_reduction (by omega) π
      rwa [map_natCast, lift_mod]
    apply primitive_of_second_level hp2 (n+1) π ρ
    · rw [map_eval π c hu, map_natCast, lift_mod]
      exact hc.1
    · rwa [map_eval ρ c hu, map_natCast]

/-- **Simultaneous reciprocal lifting.** At least `p - S.card` distinct
positive integers below `p²` are good representatives of `x` for every
map in `S` and every positive power of `p`. The lower bound is useful
whenever the family contains fewer than `p` maps. -/
theorem simultaneous (hp2 : p ≠ 2) {x : ZMod p} (hx : x ≠ 0)
    (S : Finset (ℤ × ℤ)) (hs : ∀ c ∈ S, Admissible x c) :
    ∃ Y : Finset ℕ, p - S.card ≤ Y.card ∧ ∀ y ∈ Y,
      0 < y ∧ y < p^2 ∧ (y : ZMod p) = x ∧
      ∀ c ∈ S, ∀ k : ℕ, 0 < k → Primitive (eval c (y : ZMod (p^k))) := by
  -- A union bound on digits controls all powers at once.
  let B := S.biUnion (bad x)
  let T := Finset.univ \ B
  have hb : B.card ≤ S.card := by
    simpa only [Nat.mul_one] using
      Finset.card_biUnion_le_card_mul S (bad x) 1 (fun _ h => bad_card hp2 hx (hs _ h))
  have hi : Function.Injective (lift x) := by
    intro i j h
    exact lift_injective x (congrArg (fun n : ℕ => (n : ZMod (p^2))) h)
  refine ⟨T.image (lift x), ?_, ?_⟩
  · rw [Finset.card_image_of_injective _ hi]
    unfold T
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ B), Finset.card_univ, Fintype.card_fin]
    exact Nat.sub_le_sub_left hb p
  · intro y hy
    obtain ⟨t,ht,rfl⟩ := Finset.mem_image.mp hy
    have hx' := ZMod.val_pos.mpr hx
    refine ⟨by unfold lift; omega, lift_lt x t, lift_mod x t, ?_⟩
    intro c h
    have ht' : t ∉ bad x c := fun hh =>
      (Finset.mem_sdiff.mp ht).2 (Finset.mem_biUnion.mpr ⟨c,h,hh⟩)
    exact all_powers hp2 hx (hs c h) ht'

/-- Distinct shifts modulo `p` produce distinct images at a nonzero `x`.
Therefore at most `φ(p-1)` shifts can give primitive values there. -/
private theorem count_shifts {x : ZMod p} (hx : x ≠ 0) (E : Finset ℤ)
    (hi : Set.InjOn (fun e : ℤ => (e : ZMod p)) (E : Set ℤ))
    (he : ∀ e ∈ E, Primitive (x + (e : ZMod p) * x⁻¹)) :
    E.card ≤ Nat.totient (p-1) := by
  classical
  let U := Finset.univ.filter (fun u : (ZMod p)ˣ => orderOf u = p - 1)
  -- The cyclic unit group has exactly this many full-order elements.
  have hU : U.card = Nat.totient (p-1) := by
    apply IsCyclic.card_orderOf_eq_totient
    rw [ZMod.card_units]
  rw [← hU]
  refine le_trans ?_ (Finset.card_image_le (f := fun u : (ZMod p)ˣ => (u : ZMod p)))
  apply Finset.card_le_card_of_injOn (fun e : ℤ => x + (e : ZMod p) * x⁻¹)
  · intro e h
    have hv := he e h
    refine Finset.mem_image.mpr ⟨hv.1.unit, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩,
      hv.1.unit_spec⟩
    rw [← orderOf_units, IsUnit.unit_spec, hv.2, Nat.totient_prime (Fact.out : p.Prime)]
  · intro e h f k hef
    exact hi h k (mul_right_cancel₀ (inv_ne_zero hx) (add_left_cancel hef))

/-- **Simultaneous shifts.** Choose one integer representative of each
desired shift modulo `p`. Even after including *all* the admissible shifts,
at least `p - φ(p-1)` lifts work at every level. Including zero in the
chosen set of representatives also forces the lift itself to be primitive
whenever `x` is primitive. -/
theorem shifts (hp2 : p ≠ 2) {x : ZMod p} (hx : x ≠ 0)
    (E : Finset ℤ) (hi : Set.InjOn (fun e : ℤ => (e : ZMod p)) (E : Set ℤ)) :
    ∃ Y : Finset ℕ, p - Nat.totient (p-1) ≤ Y.card ∧ ∀ y ∈ Y,
      0 < y ∧ y < p^2 ∧ (y : ZMod p) = x ∧
      ∀ e ∈ E, Primitive (x + (e : ZMod p) * x⁻¹) → x^2 ≠ (e : ZMod p) →
      ∀ k : ℕ, 0 < k →
        Primitive ((y : ZMod (p^k)) + (e : ZMod (p^k)) * (y : ZMod (p^k))⁻¹) := by
  classical
  let T := E.filter (fun e : ℤ => Primitive (x + (e : ZMod p) * x⁻¹) ∧ x^2 ≠ (e : ZMod p))
  let S := T.image (fun e => ((1 : ℤ), e))
  have had : ∀ c ∈ S, Admissible x c := by
    intro c hc
    obtain ⟨e,he,rfl⟩ := Finset.mem_image.mp hc
    simpa only [Admissible, eval, Int.cast_one, one_mul] using (Finset.mem_filter.mp he).2
  have ht : T.card ≤ Nat.totient (p-1) :=
    count_shifts hx T
      (hi.mono (show (T : Set ℤ) ⊆ (E : Set ℤ) from fun _ h => (Finset.mem_filter.mp h).1))
      (fun _ h => (Finset.mem_filter.mp h).2.1)
  have hs : S.card ≤ Nat.totient (p-1) := Finset.card_image_le.trans ht
  obtain ⟨Y,hY,hwork⟩ := simultaneous hp2 hx S had
  refine ⟨Y,(Nat.sub_le_sub_left hs p).trans hY,?_⟩
  intro y hy
  obtain ⟨hy₀,hy₂,hred,hall⟩ := hwork y hy
  refine ⟨hy₀,hy₂,hred,?_⟩
  intro e h hprim hder k hk
  have hm : ((1 : ℤ),e) ∈ S :=
    Finset.mem_image.mpr ⟨e,Finset.mem_filter.mpr ⟨h,hprim,hder⟩,rfl⟩
  simpa only [eval, Int.cast_one, one_mul] using hall (1,e) hm k hk

/-! ## Prescribing every failure set

At a primitive residue, a family of scalar multiples of the identity
already attains the uniform lower bound. We construct one coefficient
pair for each digit to exclude. -/

/-- Scaling by the Fermat power of a particular lift preserves the map
modulo `p` but maps that lift to its `p`th power modulo `p²`. -/
private def forbid (x : ZMod p) (t : Fin p) : ℤ × ℤ :=
  ((lift x t : ℤ) ^ (p-1), 0)

/-- Reduction of the chosen coefficient is one. -/
private theorem admissible_forbid {x : ZMod p} (hx : Primitive x) (t : Fin p) :
    Admissible x (forbid x t) := by
  have hf : x ^ (p-1) = 1 := by
    rw [← Nat.totient_prime (Fact.out : p.Prime), ← hx.2, pow_orderOf_eq_one]
  simp only [Admissible, forbid, eval, Int.cast_pow, Int.cast_natCast, lift_mod, hf,
    Int.cast_zero, one_mul, zero_mul, add_zero]
  exact ⟨hx, pow_ne_zero _ hx.1.ne_zero⟩

/-- At the chosen digit Euler's theorem forces the second-level obstruction. -/
private theorem mem_bad_forbid {x : ZMod p} (hx : Primitive x) (t : Fin p) :
    t ∈ bad x (forbid x t) := by
  have hp : p.Prime := Fact.out
  let π : ZMod (p^2) →+* ZMod p := ZMod.castHom (dvd_pow_self _ (by decide)) _
  have hu : IsUnit (lift x t : ZMod (p^2)) := by
    apply unit_of_reduction (by decide) π
    rw [map_natCast, lift_mod]
    exact hx.1.ne_zero
  have heuler : (lift x t : ZMod (p^2)) ^ (p*(p-1)) = 1 := by
    have hu' := congrArg (fun u : (ZMod (p^2))ˣ => (u : ZMod (p^2))) (ZMod.pow_totient hu.unit)
    simpa only [Units.val_pow_eq_pow_val, IsUnit.unit_spec, Units.val_one,
      Nat.totient_prime_pow_succ hp 1, pow_one] using hu'
  apply Finset.mem_filter.mpr
  refine ⟨Finset.mem_univ _, ?_⟩
  simp only [forbid, eval, Int.cast_pow, Int.cast_natCast, Int.cast_zero, zero_mul, add_zero]
  rw [← pow_succ, Nat.sub_add_cancel hp.pos, ← pow_mul, heuler]

/-- **Sharpness.** For every prescribed set of digits `D`, there are
exactly `D.card` admissible scalar maps whose joint lifts are precisely the
digits outside `D`. In particular one cannot guarantee a lift for `p` maps. -/
theorem sharp (hp2 : p ≠ 2) {x : ZMod p} (hx : Primitive x) (D : Finset (Fin p)) :
    ∃ S : Finset (ℤ × ℤ), S.card = D.card ∧
      (∀ c ∈ S, c.2 = 0 ∧ Admissible x c) ∧
      ∀ t : Fin p, (t ∉ D ↔ ∀ c ∈ S, ∀ k : ℕ, 0 < k →
        Primitive (eval c (lift x t : ZMod (p^k)))) := by
  have hsingle (i j : Fin p) (h : i ∈ bad x (forbid x j)) : i = j :=
    Finset.card_le_one.mp (bad_card hp2 hx.1.ne_zero (admissible_forbid hx j))
      i h j (mem_bad_forbid hx j)
  -- The singleton obstruction recovers the digit, hence determines it uniquely.
  have hi : Function.Injective (forbid x) := by
    intro i j he
    apply hsingle
    rw [← he]
    exact mem_bad_forbid hx i
  refine ⟨D.image (forbid x), Finset.card_image_of_injective _ hi, ?_, ?_⟩
  · intro c hc
    obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hc
    exact ⟨rfl,admissible_forbid hx j⟩
  · intro t
    constructor
    · intro ht c hc
      obtain ⟨j,hj,rfl⟩ := Finset.mem_image.mp hc
      exact all_powers hp2 hx.1.ne_zero (admissible_forbid hx j)
        (fun h => ht ((hsingle t j h).symm ▸ hj))
    · intro hall ht
      -- A successful second-level value has order p*(p-1), larger than p-1.
      have he := (hall _ (Finset.mem_image.mpr ⟨t,ht,rfl⟩) 2 (by decide)).2
      have hp : p.Prime := Fact.out
      rw [Nat.totient_prime_pow_succ hp 1, pow_one] at he
      have hp' := hp.two_le
      have hle := orderOf_le_of_pow_eq_one (show 0 < p-1 by omega)
        (Finset.mem_filter.mp (mem_bad_forbid hx t)).2
      rw [he] at hle
      exact (lt_mul_of_one_lt_left (show 0 < p-1 by omega) hp.one_lt).not_ge hle

/-- If `x²` equals a square root of unity, the order of `x` divides four.
This removes the only derivative obstruction for the signed reciprocal pair. -/
private theorem sq_ne_sign (hp : 5 < p) {x : ZMod p} (hx : Primitive x)
    {s : ℤ} (hs : s^2 = 1) : x^2 ≠ (s : ZMod p) := by
  intro h
  have he : x^4 = 1 := by
    rw [show 4 = 2*2 by decide, pow_mul, h, ← Int.cast_pow, hs, Int.cast_one]
  have hd := orderOf_dvd_of_pow_eq_one he
  rw [hx.2, Nat.totient_prime (Fact.out : p.Prime)] at hd
  have := Nat.le_of_dvd (by decide) hd
  omega

/-- A lift for a signed reciprocal sum uses two coefficient pairs, including
the identity map to ensure primitivity of the argument itself. -/
theorem signed_lifts (hp : 5 < p) {x : ZMod p} (hx : Primitive x)
    {s : ℤ} (hs : s^2 = 1) (hf : Primitive (x + (s : ZMod p) * x⁻¹)) :
    ∃ Y : Finset ℕ, p - 2 ≤ Y.card ∧ ∀ y ∈ Y,
      0 < y ∧ y < p^2 ∧ (y : ZMod p) = x ∧ ∀ k : ℕ, 0 < k →
        Primitive (y : ZMod (p^k)) ∧
        Primitive ((y : ZMod (p^k)) + (s : ZMod (p^k)) * (y : ZMod (p^k))⁻¹) := by
  let S : Finset (ℤ × ℤ) := {(1,0), (1,s)}
  have hx' := hx.1.ne_zero
  -- Only the signed map needs the exclusion of fourth roots of unity.
  have had : ∀ c ∈ S, Admissible x c := by
    intro c hc
    simp only [S, Finset.mem_insert, Finset.mem_singleton] at hc
    rcases hc with rfl|rfl
    · simpa [Admissible, eval, hx'] using hx
    · simpa [Admissible, eval] using And.intro hf (sq_ne_sign hp hx hs)
  obtain ⟨Y,hY,hwork⟩ := simultaneous (by omega) hx' S had
  have hcard : S.card ≤ 2 := by
    have h := Finset.card_insert_le ((1,0) : ℤ × ℤ) {(1,s)}
    simpa [S] using h
  refine ⟨Y, le_trans (Nat.sub_le_sub_left hcard p) hY, ?_⟩
  intro y hy
  obtain ⟨hy₀,hy₂,hred,hk⟩ := hwork y hy
  refine ⟨hy₀,hy₂,hred,?_⟩
  intro k hk'
  constructor
  · simpa [eval] using hk (1,0) (by simp [S]) k hk'
  · simpa [eval] using hk (1,s) (by simp [S]) k hk'

#print axioms simultaneous
#print axioms shifts
#print axioms sharp
#print axioms signed_lifts

end Slop.Reciprocal
