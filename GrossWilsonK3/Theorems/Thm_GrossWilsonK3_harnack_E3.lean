import Mathlib

open Metric

namespace GrossWilsonK3

/-- Harnack's inequality in `ℝ³`: if `V` is harmonic and positive on the ball `B(c, R)`, then for
`x` in the ball, with `d = |x - c|`,
`R(R - d)/(R + d)² · V(c) ≤ V(x) ≤ R(R + d)/(R - d)² · V(c)`
(Gilbarg–Trudinger, Problem 2.6, in dimension 3). -/
theorem harnack_E3 (c : EuclideanSpace ℝ (Fin 3)) (R : ℝ) (hR : 0 < R)
    (V : EuclideanSpace ℝ (Fin 3) → ℝ)
    (hV : InnerProductSpace.HarmonicOnNhd V (ball c R))
    (hpos : ∀ x ∈ ball c R, 0 < V x) (x : EuclideanSpace ℝ (Fin 3)) (hx : x ∈ ball c R) :
    R * (R - dist x c) / (R + dist x c) ^ 2 * V c ≤ V x ∧
      V x ≤ R * (R + dist x c) / (R - dist x c) ^ 2 * V c := by
  sorry

end GrossWilsonK3
