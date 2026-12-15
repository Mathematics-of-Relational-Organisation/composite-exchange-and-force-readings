import MroPersistence.MatchedClock
import Mathlib.Tactic.LinearCombination

namespace Organization
open DistinctionsDynamics.CommonSource DistinctionsDynamics.MatchedClock

namespace Probes

/-- Unnormalized law on two signs with branch mass d and signed source weight w. -/
noncomputable def pair (d w s t b l : ℝ) := ((1 + b*l*s*t)*d + (b*s + l*t)*w) / 4

def mass (p : ℝ → ℝ → ℝ) := p 1 1 + p 1 (-1) + p (-1) 1 + p (-1) (-1)
def body (p : ℝ → ℝ → ℝ) := p 1 1 + p 1 (-1) - p (-1) 1 - p (-1) (-1)
def light (p : ℝ → ℝ → ℝ) := p 1 1 - p 1 (-1) + p (-1) 1 - p (-1) (-1)
def joint (p : ℝ → ℝ → ℝ) := p 1 1 - p 1 (-1) - p (-1) 1 + p (-1) (-1)

theorem recover (p : ℝ → ℝ → ℝ) (b l : ℝ)
    (hb : b = 1 ∨ b = -1) (hl : l = 1 ∨ l = -1) :
    p b l = (mass p + b * body p + l * light p + b*l * joint p) / 4 := by
  rcases hb with rfl | rfl <;> rcases hl with rfl | rfl <;>
    unfold mass body light joint <;> ring

theorem pair_moments (d w s t : ℝ) :
    mass (pair d w s t) = d ∧ body (pair d w s t) = s*w ∧
    light (pair d w s t) = t*w ∧ joint (pair d w s t) = s*t*d := by
  unfold mass body light joint pair
  constructor
  · ring
  exact ⟨by ring, by ring, by ring⟩

theorem source_branch (m α β s t z b l : ℝ) :
    let term := fun q : ℝ =>
      (1+q*m)*(1+b*q*s)*(1+l*q*t)*(1+z*(α+q*β))/16
    term 1 + term (-1) =
      pair ((1+z*(α+β*m))/2) ((m*(1+z*α)+z*β)/2) s t b l := by
  dsimp only [pair]
  ring

theorem ratio_identity (s t w : ℝ) :
    (s*t)*(s*w) = s^2*(t*w) ∧ (s*t)*(t*w) = t^2*(s*w) := by
  constructor <;> ring

/-- Calibrate on a single branch and transport to a new one without
using its optical mean. No division occurs on the held-out branch. -/
theorem forecast (s t w v : ℝ) (h : s*w ≠ 0) :
    t*v = (t*w) / (s*w) * (s*v) := by
  rw [div_mul_eq_mul_div, eq_div_iff h]
  ring

/-- Clock triggered by the body, with z coding the two opposite outcomes. -/
noncomputable def selected (m s t k z b l : ℝ) := pair 1 m s t b l * (1+z*k*b)/2

theorem selected_moments (m s t k z : ℝ) :
    mass (selected m s t k z) = (1+z*k*m*s)/2 ∧
    body (selected m s t k z) = (m*s+z*k)/2 ∧
    light (selected m s t k z) = (m*t+z*k*s*t)/2 ∧
    joint (selected m s t k z) = (s*t+z*k*m*t)/2 := by
  unfold mass body light joint selected pair
  constructor
  · ring
  exact ⟨by ring, by ring, by ring⟩

theorem residual (m s t k : ℝ) :
    2*(joint (selected m s t k 1) - s*t*mass (selected m s t k 1)) =
    k*m*t*(1-s^2) := by
  rw [(selected_moments ..).2.2.2, (selected_moments ..).1]
  ring

/-- Even if calibration can change, zero mean cannot hide the mechanism
inside the open family. The proof includes the zero-product case. -/
theorem balanced_excluded (s t k a b w : ℝ)
    (signal : 0 < k) (inside : a^2 < 1) (optical : 0 < b)
    (sameJoint : a*b = s*t)
    (sameBody : a*w = k) (sameLight : b*w = k*s*t) : False := by
  have ne : w ≠ 0 := by
    intro h
    rw [h, mul_zero] at sameBody
    exact signal.ne sameBody
  have eq : (1 - a^2) * b * w = 0 := by
    calc
      _ = b*w - (a*w)*(a*b) := by ring
      _ = 0 := by rw [sameLight, sameBody, sameJoint]; ring
  exact (mul_ne_zero (mul_ne_zero (sub_pos.mpr inside).ne' optical.ne') ne) eq

/-- Agreement is required only on actual binary outcomes. The polynomial
expressions away from these points have no experimental meaning. -/
def Same (p q : ℝ → ℝ → ℝ) : Prop :=
  ∀ b l, (b = 1 ∨ b = -1) → (l = 1 ∨ l = -1) → p b l = q b l

theorem same_moments {p q : ℝ → ℝ → ℝ} (h : Same p q) :
    mass p = mass q ∧ body p = body q ∧ light p = light q ∧ joint p = joint q := by
  have pp := h 1 1 (.inl rfl) (.inl rfl)
  have pn := h 1 (-1) (.inl rfl) (.inr rfl)
  have np := h (-1) 1 (.inr rfl) (.inl rfl)
  have nn := h (-1) (-1) (.inr rfl) (.inr rfl)
  simp only [mass, body, light, joint, pp, pn, np, nn, and_self]

/-- A body-selected table is excluded even when the rival is allowed arbitrary
real branch masses and signed weights. Shared probe coefficients are essential. -/
theorem body_excludes_source (m s t k a b dp dm wp wm : ℝ)
    (drive : 0 < k) (probe : 0 < t) (interior : s^2 < 1)
    (rival : a^2 < 1) (optical : 0 < b)
    (plus : Same (selected m s t k 1) (pair dp wp a b))
    (minus : Same (selected m s t k (-1)) (pair dm wm a b)) : False := by
  obtain ⟨massP, bodyP, lightP, jointP⟩ := same_moments plus
  obtain ⟨massM, _, _, jointM⟩ := same_moments minus
  rw [(selected_moments ..).1, (pair_moments ..).1] at massP massM
  rw [(selected_moments ..).2.2.2, (pair_moments ..).2.2.2] at jointP jointM
  rw [(selected_moments ..).2.1, (pair_moments ..).2.1] at bodyP
  rw [(selected_moments ..).2.2.1, (pair_moments ..).2.2.1] at lightP
  have equal : a*b = s*t := by
    linear_combination a*b*(massP + massM) - jointP - jointM
  have zero : k*m*t*(1-s^2) = 0 := by
    rw [← residual, (same_moments plus).2.2.2, (same_moments plus).1,
      (pair_moments ..).2.2.2, (pair_moments ..).1, equal]
    ring
  have balanced : m = 0 := by
    by_contra live
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero drive.ne' live) probe.ne')
      (sub_pos.mpr interior).ne') zero
  subst m
  apply balanced_excluded s t k a b (2*wp) drive rival optical equal
  · linear_combination -2 * bodyP
  · linear_combination -2 * lightP

/-- Express both actual DoD tables in one basis of binary moments. -/
theorem source_table (m s t α β : ℝ) (b l c : Bool) :
    joint3 m s t α β b l c =
      pair (denominator m α β c / 2) (numerator m α β c / 2) s t (sign b) (sign l) := by
  rw [joint3_closed]
  unfold pair
  ring

theorem selected_table (m s t k : ℝ) (b l c : Bool) :
    bodyClockJoint m s t k b l c = selected m s t k (sign c) (sign b) (sign l) := by
  rw [bodyClockJoint, binaryJoint_closed]
  unfold selected pair binaryKernel binaryWeight
  ring

/-- A refitted source cannot reproduce the two body-selected branches. -/
theorem native_tables_differ (m s t k r a b α β : ℝ)
    (drive : 0 < k) (probe : 0 < t) (interior : s^2 < 1)
    (rival : a^2 < 1) (optical : 0 < b) :
    ¬ ∀ i j c, bodyClockJoint m s t k i j c = joint3 r a b α β i j c := by
  intro eq
  have branch (c : Bool) : Same (selected m s t k (sign c))
      (pair (denominator r α β c / 2) (numerator r α β c / 2) a b) := by
    have h (i j : Bool) := (selected_table m s t k i j c).symm.trans
      ((eq i j c).trans (source_table r a b α β i j c))
    rintro _ _ (rfl | rfl) (rfl | rfl)
    · exact h true true
    · exact h true false
    · exact h false true
    · exact h false false
  exact body_excludes_source m s t k a b _ _ _ _ drive probe interior rival optical
    (branch true) (branch false)

end Probes
end Organization
