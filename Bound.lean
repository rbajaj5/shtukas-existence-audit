module
import all P.M91195

open w357961
#print w357961.v810778.w423685
#print axioms w357961.v816579.w091369
#print axioms w357961.v816579.w761452
#print axioms w357961.v810778.v211985
#print axioms w357961.v810778.w423685

theorem exact_lower_bound :
    ∃ (δ : ℝ) (C : ℕ), 0 < δ ∧ ∃ᶠ N : ℕ in Filter.atTop,
      ∀ J : ℕ, (J : ℝ) ≤ 2 ^ (δ * N) →
        ¬ w746401 N J (1 / 2 ^ (C * N)) (1 / 2 ^ (2 * C * N)) :=
  v810778.w423685
#print axioms exact_lower_bound
