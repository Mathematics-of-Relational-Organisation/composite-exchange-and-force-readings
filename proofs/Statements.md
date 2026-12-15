# Selected Lean statements

Volume VIII · Composite Exchange and Force Readings

The types expose implicit arguments. Each axiom list includes transitive dependencies. Paths start in the directory containing the sibling packages.

## 1.1 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
@DistinctionsDynamics.CompositeExchange.joint_weight : ∀ {ι : Type u_1} {κ : Type u_2} [inst : Fintype ι]
  [inst_1 : Fintype κ] (v : Equiv.Perm ι) (q : Equiv.Perm κ) (g : ι → ι → ℂ) (s : κ → κ → ℂ),
  ∑ i, ∑ a, g (v i) i * s (q a) a = (∑ i, g (v i) i) * ∑ a, s (q a) a
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
@DistinctionsDynamics.CompositeExchange.trace_exchange : ∀ {ι : Type u_1} {κ : Type u_2} [inst : Fintype ι]
  (v : Equiv.Perm ι) (q : Equiv.Perm κ),
  Function.Involutive ⇑v →
    ∀ (g : ι → ι → ℂ) (s : κ → κ → ℂ),
      ∑ i, g i i = 1 →
        ∀ (u w : ℝ) (a b : κ),
          DistinctionsDynamics.CompositeExchange.reduced v q g s u w a b =
            ↑u ^ 2 * s a b + ↑w ^ 2 * s (q a) (q b) + (Complex.I * ↑u * ↑w * ∑ i, g (v i) i) * (s (q a) b - s a (q b))
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 1.3 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
DistinctionsDynamics.CompositeExchange.replacement : ∀ (r c d : ℝ),
  ↑c ^ 2 - ↑d ^ 2 + Complex.I * ↑r * (2 * ↑c * ↑d) - (↑c + Complex.I * ↑r * ↑d) ^ 2 = -(1 - ↑r ^ 2) * ↑d ^ 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 2.2 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
DistinctionsDynamics.CompositeExchange.distance_identity : ∀ (x a b r c d : ℝ),
  c ^ 2 + d ^ 2 = 1 →
    (x * c) ^ 2 + ((a - b) * c) ^ 2 + (r * x * a * d) ^ 2 =
      x ^ 2 + (a - b) ^ 2 - (x ^ 2 + (a - b) ^ 2 - (r * x * a) ^ 2) * d ^ 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.CompositeExchange.contraction : ∀ (x a b r c d : ℝ),
  c ^ 2 + d ^ 2 = 1 → (r * a) ^ 2 ≤ 1 → (x * c) ^ 2 + ((a - b) * c) ^ 2 + (r * x * a * d) ^ 2 ≤ x ^ 2 + (a - b) ^ 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 2.7 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
DistinctionsDynamics.CompositeExchange.cost_radius : ∀ (x a b r L : ℝ),
  (x * (1 - L)) ^ 2 + (b + (a - b) * L) ^ 2 + (r * x * a) ^ 2 * L * (1 - L) - (x ^ 2 + b ^ 2) =
    (2 * b * (a - b) - 2 * x ^ 2 + (r * x * a) ^ 2) * L + (x ^ 2 + (a - b) ^ 2 - (r * x * a) ^ 2) * L ^ 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.CompositeExchange.opposite_readings : ∀ (r a b : ℝ),
  r * ((1 + a * b) / 2) + r * ((1 + -a * b) / 2) = r ∧ r * ((1 + a * b) / 2) - r * ((1 + -a * b) / 2) = r * a * b
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 4.3 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
@DistinctionsDynamics.CompositeExchange.preserved_agreement : ∀ {ι : Type u_1} [inst : Fintype ι] (v : Equiv.Perm ι),
  Function.Involutive ⇑v →
    ∀ (p : ι → ℂ),
      (∀ (i : ι), p (v i) = p i) →
        ∀ (g : ι → ι → ℂ) (u w : ℝ),
          u ^ 2 + w ^ 2 = 1 →
            ∑ i, p i * (↑u ^ 2 * g i i + ↑w ^ 2 * g (v i) (v i) + Complex.I * ↑u * ↑w * (g (v i) i - g i (v i))) =
              ∑ i, p i * g i i
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 4.4 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
DistinctionsDynamics.CompositeExchange.matching_tables : DistinctionsDynamics.CompositeExchange.first.Perm
    DistinctionsDynamics.CompositeExchange.second ∧
  DistinctionsDynamics.CompositeExchange.margins DistinctionsDynamics.CompositeExchange.first =
      [11, 13, 24, 11, 13, 24] ∧
    DistinctionsDynamics.CompositeExchange.margins DistinctionsDynamics.CompositeExchange.second =
        DistinctionsDynamics.CompositeExchange.margins DistinctionsDynamics.CompositeExchange.first ∧
      DistinctionsDynamics.CompositeExchange.same DistinctionsDynamics.CompositeExchange.first = 24 ∧
        DistinctionsDynamics.CompositeExchange.same DistinctionsDynamics.CompositeExchange.second = 36
~~~

Logical axioms · propext

## 6.1 · MroMatter.CompositeExchange

Prerequisite source in Volume VII · `the-organisation-of-matter/lean/MroMatter/CompositeExchange.lean`

Finite trace expansion, replacement identity, distance contraction, radius, signed overlap, preservation under a permutation, scalar survival simplification, tables and quadratic cancellation. The native specialisation, inversion, fold calculation and clock expansion use the written proofs.

~~~lean
DistinctionsDynamics.CompositeExchange.clock_residual : ∀ (p q b h : ℝ),
  p - q * (2 * h) ^ 2 + b * (2 * h) ^ 4 - 4 * (p - q * h ^ 2 + b * h ^ 4) + 3 * p = 12 * b * h ^ 4
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 3.1 · MroPersistence.Matter

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/Matter.lean`

Finite spectral identities and derivatives. Uniqueness, integral error control and the inverse classification use the written arguments.

~~~lean
DistinctionsDynamics.Matter.shell_split : ∀ (x c s : ℝ),
  c ^ 2 + s ^ 2 = 1 → x * c ^ 2 + x * s ^ 2 = x ∧ x * c ^ 2 - x / 2 = x / 2 * (c ^ 2 - s ^ 2)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 3.2 · MroPersistence.Matter

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/Matter.lean`

Finite spectral identities and derivatives. Uniqueness, integral error control and the inverse classification use the written arguments.

~~~lean
DistinctionsDynamics.Matter.spectral_term : ∀ (l t : ℝ),
  0 < 1 + t * l → HasDerivAt (fun x => (1 + x * l) * Real.log (1 + x * l)) (l * Real.log (1 + t * l) + l) t
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
@DistinctionsDynamics.Matter.spectral_slope : ∀ {ι : Type u_1} [inst : Fintype ι] (l : ι → ℝ) (t : ℝ),
  ∑ i, l i = 0 →
    (∀ (i : ι), 0 < 1 + t * l i) →
      HasDerivAt (fun x => (∑ i, (1 + x * l i) * Real.log (1 + x * l i)) / ↑(Fintype.card ι))
        ((∑ i, l i * Real.log (1 + t * l i)) / ↑(Fintype.card ι)) t
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
@DistinctionsDynamics.Matter.spectral_curvature : ∀ {ι : Type u_1} [inst : Fintype ι] (l : ι → ℝ) (t : ℝ),
  (∀ (i : ι), 0 < 1 + t * l i) →
    HasDerivAt (fun x => (∑ i, l i * Real.log (1 + x * l i)) / ↑(Fintype.card ι))
      ((∑ i, l i ^ 2 / (1 + t * l i)) / ↑(Fintype.card ι)) t
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.Matter.scaled_defect : ∀ (t m₂ m₃ m₄ : ℝ),
  t * (m₂ * t - m₃ * t ^ 2 / 2 + m₄ * t ^ 3 / 3) - 2 * (m₂ * t ^ 2 / 2 - m₃ * t ^ 3 / 6 + m₄ * t ^ 4 / 12) =
    -m₃ * t ^ 3 / 6 + m₄ * t ^ 4 / 6
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 3.3 · MroPersistence.Matter

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/Matter.lean`

Finite spectral identities and derivatives. Uniqueness, integral error control and the inverse classification use the written arguments.

~~~lean
DistinctionsDynamics.Matter.crossing : ∀ (k : ℝ),
  1 < k →
    have t := (k - 1) / k;
    have a := 1 + k * t;
    have b := 1 - t;
    t * (k * (Real.log a - Real.log b)) = 2 * (a * Real.log a + k * b * Real.log b)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.Matter.curvature_switch : ∀ (k t : ℝ), 1 + k * t - k * (1 - t) = 2 * k * t - (k - 1)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 3.4 · MroPersistence.Matter

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/Matter.lean`

Finite spectral identities and derivatives. Uniqueness, integral error control and the inverse classification use the written arguments.

~~~lean
DistinctionsDynamics.Matter.common_profile : ∀ (u v a b : ℝ), u * b * (v * a) = v * b * (u * a)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 3.5 · MroPersistence.Matter

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/Matter.lean`

Finite spectral identities and derivatives. Uniqueness, integral error control and the inverse classification use the written arguments.

~~~lean
DistinctionsDynamics.Matter.recover_moment : ∀ (a b c : ℝ), c ≠ 0 → c * a = c * b → a = b
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 5.1, 5.2 · MroPersistence.CommonSource

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/CommonSource.lean`

The first three identities give normalisation and moments for supplied gains. The witness `even_scalar_does_not_fix_response` compares opposite biases at $s=t=1$ in the algebraic sign law. Theorem 5.1 requires $|s|<1$. The written proof of Proposition 5.2 realises the separation with $s=t=1/2$ and biases $m=\pm1/2$.

~~~lean
DistinctionsDynamics.CommonSource.binaryJoint_normalized : ∀ (c s t : ℝ),
  ∑ b, ∑ l, DistinctionsDynamics.CommonSource.binaryJoint c s t b l = 1
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.CommonSource.crossMoment_eq : ∀ (c s t : ℝ),
  DistinctionsDynamics.CommonSource.crossMoment c s t = s * t
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.CommonSource.covariance_eq : ∀ (c s t : ℝ),
  DistinctionsDynamics.CommonSource.covariance c s t = (1 - c ^ 2) * s * t
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.CommonSource.even_scalar_does_not_fix_response : (1 / 2) ^ 2 = (-1 / 2) ^ 2 ∧
  DistinctionsDynamics.CommonSource.meanB (1 / 2) 1 1 ≠ DistinctionsDynamics.CommonSource.meanB (-1 / 2) 1 1
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 5.5, 5.6, 5.7, 5.8, 5.9 · MroPersistence.MatchedClock

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/MatchedClock.lean`

Branch moments, calibration, the body-clock defect, the transported contrast in Proposition 5.9 and differences of the two specified tables. The sharp distance and finite-sample proofs remain written.

~~~lean
DistinctionsDynamics.MatchedClock.branchBodyMoment_eq : ∀ (m s t α β : ℝ) (c : Bool),
  DistinctionsDynamics.MatchedClock.branchBodyMoment m s t α β c =
    s * DistinctionsDynamics.MatchedClock.numerator m α β c / 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.branchCrossMoment_eq : ∀ (m s t α β : ℝ) (c : Bool),
  DistinctionsDynamics.MatchedClock.branchCrossMoment m s t α β c =
    s * t * DistinctionsDynamics.MatchedClock.denominator m α β c / 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.branchLightMoment_eq : ∀ (m s t α β : ℝ) (c : Bool),
  DistinctionsDynamics.MatchedClock.branchLightMoment m s t α β c =
    t * DistinctionsDynamics.MatchedClock.numerator m α β c / 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.branch_calibration : ∀ (m s t α β : ℝ) (c : Bool),
  t * DistinctionsDynamics.MatchedClock.branchBodyMoment m s t α β c =
    s * DistinctionsDynamics.MatchedClock.branchLightMoment m s t α β c
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.bodyClockConditionalJoint_defect : ∀ (m s t κ : ℝ) (c : Bool),
  0 < 1 + DistinctionsDynamics.CommonSource.sign c * κ * m * s →
    t *
          ∑ b,
            ∑ l,
              DistinctionsDynamics.CommonSource.sign b *
                DistinctionsDynamics.MatchedClock.bodyClockConditionalJoint m s t κ b l c -
        s *
          ∑ b,
            ∑ l,
              DistinctionsDynamics.CommonSource.sign l *
                DistinctionsDynamics.MatchedClock.bodyClockConditionalJoint m s t κ b l c =
      DistinctionsDynamics.CommonSource.sign c * κ * t * (1 - s ^ 2) /
        (1 + DistinctionsDynamics.CommonSource.sign c * κ * m * s)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.contrast_source : ∀ (r u v m s t α β : ℝ),
  u * t = v * s →
    DistinctionsDynamics.MatchedClock.contrast (DistinctionsDynamics.CommonSource.meanB r u v)
        (DistinctionsDynamics.CommonSource.meanL r u v) (DistinctionsDynamics.MatchedClock.joint3 m s t α β) =
      0
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.contrast_body : ∀ (r m s t κ : ℝ),
  DistinctionsDynamics.MatchedClock.contrast (DistinctionsDynamics.CommonSource.meanB r s t)
      (DistinctionsDynamics.CommonSource.meanL r s t) (DistinctionsDynamics.MatchedClock.bodyClockJoint m s t κ) =
    r * κ * t * (1 - s ^ 2)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.contrast_witness : DistinctionsDynamics.MatchedClock.contrast
    (DistinctionsDynamics.CommonSource.meanB (4 / 5) (1 / 2) (3 / 4))
    (DistinctionsDynamics.CommonSource.meanL (4 / 5) (1 / 2) (3 / 4))
    (DistinctionsDynamics.MatchedClock.bodyClockJoint 0 (1 / 2) (3 / 4) (2 / 5)) =
  9 / 50
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.MatchedClock.clock_table_difference : ∀ (b l c : Bool),
  DistinctionsDynamics.MatchedClock.joint3 0 (1 / 2) (3 / 4) 0 (4 / 5) b l c -
      DistinctionsDynamics.MatchedClock.bodyClockJoint 0 (1 / 2) (3 / 4) (2 / 5) b l c =
    9 / 160 * DistinctionsDynamics.CommonSource.sign l * DistinctionsDynamics.CommonSource.sign c
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 5.6, 5.8 · MroPersistence.SelectionClosure

Prerequisite source in Volume V · `persistence-formation-and-release/lean/MroPersistence/SelectionClosure.lean`

Comparisons under the displayed calibration constraints and a retained-law example. The refitting test is in Volume VIII.

~~~lean
DistinctionsDynamics.SelectionClosure.common_source_moment_relation : ∀ (route : Bool) (m a d e : ℝ),
  DistinctionsDynamics.SelectionClosure.moment (DistinctionsDynamics.SelectionClosure.routedLaw route m a d e) true
        false false *
      DistinctionsDynamics.SelectionClosure.moment (DistinctionsDynamics.SelectionClosure.routedLaw route m a d e) false
        true false =
    m ^ 2 *
      DistinctionsDynamics.SelectionClosure.moment (DistinctionsDynamics.SelectionClosure.routedLaw route m a d e) true
        true false
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
DistinctionsDynamics.SelectionClosure.common_squared_calibration : ∀ (route : Bool) (m a d e : ℝ),
  d ^ 2 *
      DistinctionsDynamics.SelectionClosure.moment (DistinctionsDynamics.SelectionClosure.routedLaw route m a d e) true
          false false ^
        2 =
    a ^ 2 *
      DistinctionsDynamics.SelectionClosure.moment (DistinctionsDynamics.SelectionClosure.routedLaw route m a d e) false
          true false ^
        2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## Chapter 6 · DistinctionsDynamics.Part5.Cosmology

Prerequisite source in Volume III · `native-dynamics-and-reachability/lean/DistinctionsDynamics/Part5/Cosmology.lean`

Finite-stage and quadratic identities. No metric, sky map or clock calibration is supplied.

~~~lean
@DistinctionsDynamics.blank_wobble_isotropy_quadratic : ∀ {ε : ℝ},
  0 ≤ ε →
    ε < 1 →
      DistinctionsDynamics.creditCont (-ε) = DistinctionsDynamics.creditCont ε ∧
        ε ^ 2 / 2 ≤ DistinctionsDynamics.creditCont ε
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## Chapter 6 · DistinctionsDynamics.Part6.StructuralBoundary

Prerequisite source in Volume III · `native-dynamics-and-reachability/lean/DistinctionsDynamics/Part6/StructuralBoundary.lean`

A common factor cancels in the specified ratio. Proportionality is an input.

~~~lean
@DistinctionsDynamics.shared_stage_ratio_cancellation : ∀ {u1 u2 c1 c2 : ℝ},
  u1 ≠ 0 → u2 ≠ 0 → u1 * c1 / (u1 * c2) = u2 * c1 / (u2 * c2)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

## 5.5, 5.8 · MroExchange.Probes

[Source](../lean/MroExchange/Probes.lean) · `composite-exchange-and-force-readings/lean/MroExchange/Probes.lean`

A conditional forecast and separation even with fitted rival gains shared across both branches. The total variation limit and realisation of all admissible tables remain written.

~~~lean
Organization.Probes.forecast : ∀ (s t w v : ℝ), s * w ≠ 0 → t * v = t * w / (s * w) * (s * v)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.body_excludes_source : ∀ (m s t k a b dp dm wp wm : ℝ),
  0 < k →
    0 < t →
      s ^ 2 < 1 →
        a ^ 2 < 1 →
          0 < b →
            Organization.Probes.Same (Organization.Probes.selected m s t k 1) (Organization.Probes.pair dp wp a b) →
              Organization.Probes.Same (Organization.Probes.selected m s t k (-1))
                  (Organization.Probes.pair dm wm a b) →
                False
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.native_tables_differ : ∀ (m s t k r a b α β : ℝ),
  0 < k →
    0 < t →
      s ^ 2 < 1 →
        a ^ 2 < 1 →
          0 < b →
            ¬∀ (i j c : Bool),
                DistinctionsDynamics.MatchedClock.bodyClockJoint m s t k i j c =
                  DistinctionsDynamics.MatchedClock.joint3 r a b α β i j c
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.recover : ∀ (p : ℝ → ℝ → ℝ) (b l : ℝ),
  b = 1 ∨ b = -1 →
    l = 1 ∨ l = -1 →
      p b l =
        (Organization.Probes.mass p + b * Organization.Probes.body p + l * Organization.Probes.light p +
            b * l * Organization.Probes.joint p) /
          4
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.pair_moments : ∀ (d w s t : ℝ),
  Organization.Probes.mass (Organization.Probes.pair d w s t) = d ∧
    Organization.Probes.body (Organization.Probes.pair d w s t) = s * w ∧
      Organization.Probes.light (Organization.Probes.pair d w s t) = t * w ∧
        Organization.Probes.joint (Organization.Probes.pair d w s t) = s * t * d
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.source_branch : ∀ (m α β s t z b l : ℝ),
  have term := fun q => (1 + q * m) * (1 + b * q * s) * (1 + l * q * t) * (1 + z * (α + q * β)) / 16;
  term 1 + term (-1) = Organization.Probes.pair ((1 + z * (α + β * m)) / 2) ((m * (1 + z * α) + z * β) / 2) s t b l
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.ratio_identity : ∀ (s t w : ℝ),
  s * t * (s * w) = s ^ 2 * (t * w) ∧ s * t * (t * w) = t ^ 2 * (s * w)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.selected_moments : ∀ (m s t k z : ℝ),
  Organization.Probes.mass (Organization.Probes.selected m s t k z) = (1 + z * k * m * s) / 2 ∧
    Organization.Probes.body (Organization.Probes.selected m s t k z) = (m * s + z * k) / 2 ∧
      Organization.Probes.light (Organization.Probes.selected m s t k z) = (m * t + z * k * s * t) / 2 ∧
        Organization.Probes.joint (Organization.Probes.selected m s t k z) = (s * t + z * k * m * t) / 2
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.residual : ∀ (m s t k : ℝ),
  2 *
      (Organization.Probes.joint (Organization.Probes.selected m s t k 1) -
        s * t * Organization.Probes.mass (Organization.Probes.selected m s t k 1)) =
    k * m * t * (1 - s ^ 2)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.balanced_excluded : ∀ (s t k a b w : ℝ),
  0 < k → a ^ 2 < 1 → 0 < b → a * b = s * t → a * w = k → b * w = k * s * t → False
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
@Organization.Probes.same_moments : ∀ {p q : ℝ → ℝ → ℝ},
  Organization.Probes.Same p q →
    Organization.Probes.mass p = Organization.Probes.mass q ∧
      Organization.Probes.body p = Organization.Probes.body q ∧
        Organization.Probes.light p = Organization.Probes.light q ∧
          Organization.Probes.joint p = Organization.Probes.joint q
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.source_table : ∀ (m s t α β : ℝ) (b l c : Bool),
  DistinctionsDynamics.MatchedClock.joint3 m s t α β b l c =
    Organization.Probes.pair (DistinctionsDynamics.MatchedClock.denominator m α β c / 2)
      (DistinctionsDynamics.MatchedClock.numerator m α β c / 2) s t (DistinctionsDynamics.CommonSource.sign b)
      (DistinctionsDynamics.CommonSource.sign l)
~~~

Logical axioms · Classical.choice, Quot.sound, propext

~~~lean
Organization.Probes.selected_table : ∀ (m s t k : ℝ) (b l c : Bool),
  DistinctionsDynamics.MatchedClock.bodyClockJoint m s t k b l c =
    Organization.Probes.selected m s t k (DistinctionsDynamics.CommonSource.sign c)
      (DistinctionsDynamics.CommonSource.sign b) (DistinctionsDynamics.CommonSource.sign l)
~~~

Logical axioms · Classical.choice, Quot.sound, propext
