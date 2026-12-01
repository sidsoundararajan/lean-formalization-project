import Mathlib
import Definitions.Def_GrossWilsonK3_CanonicalCoords

open Metric

namespace GrossWilsonK3

/-- The Gibbons–Hawking coordinates of an `S¹`-invariant Ricci-flat metric in canonical form
(Gross–Wilson §2, the converse construction before Remark 2.7). Over the disc `B` of radius `R`,
with fibre volume `ε` for every fibre, there is a real coordinate `u` on `T*_B = ℂ × B`
(`du = -W dx₂ + Re(i W b dy)`, the moment map of the `S¹`-action) and a function `V` on
`B × ℝ ⊆ ℝ³` (coordinates `(y₁, y₂, u)`) such that
* `V` is harmonic and positive on `B × ℝ`,
* `V` is `ε`-periodic in `u`,
* `V(y, u(x, y)) = W(x, y)⁻¹`,
* the integral of `V(y, ·)` over one period is `Im τ(y)`, the area of the fibre. -/
theorem gibbonsHawking (R : ℝ) (hR : 0 < R) (τ : ℂ → ℂ)
    (hτ : DifferentiableOn ℂ τ (ball 0 R)) (hτim : ∀ y ∈ ball (0 : ℂ) R, 0 < (τ y).im)
    (W : C2 → ℝ) (b : C2 → ℂ) (hg : IsS1InvRicciFlatCanonical R τ W b) (ε : ℝ)
    (hvol : ∀ y ∈ ball (0 : ℂ) R, canonFibreVolume τ W y = ε) :
    ∃ (u : C2 → ℝ) (V : EuclideanSpace ℝ (Fin 3) → ℝ),
      InnerProductSpace.HarmonicOnNhd V {q | q 0 ^ 2 + q 1 ^ 2 < R ^ 2} ∧
      (∀ q : EuclideanSpace ℝ (Fin 3), q 0 ^ 2 + q 1 ^ 2 < R ^ 2 → 0 < V q) ∧
      (∀ y ∈ ball (0 : ℂ) R, ∀ s : ℝ,
        V (WithLp.toLp 2 ![y.re, y.im, s + ε]) = V (WithLp.toLp 2 ![y.re, y.im, s])) ∧
      (∀ p ∈ tubeOver R, W p * V (WithLp.toLp 2 ![p.2.re, p.2.im, u p]) = 1) ∧
      (∀ y ∈ ball (0 : ℂ) R,
        ∫ s in (0 : ℝ)..ε, V (WithLp.toLp 2 ![y.re, y.im, s]) = (τ y).im) := by
  sorry

end GrossWilsonK3
