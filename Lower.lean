module

import P.M32970

open w357961
namespace ExistenceAudit

-- The two witnesses are shared across all inputs. The exponent h is per term.
theorem cycle_value {N : ℕ} (u : w737099 N) (x : Fin 4 → Fin (2 ^ N)) :
    u.v080867 x =
      (∑ a, ∑ b, ∑ c, ∑ d, (u.table 0 (x 0) a c : ℝ) * (u.table 1 (x 1) a d : ℝ) *
        (u.table 2 (x 2) b d : ℝ) * (u.table 3 (x 3) b c : ℝ)) / 2 ^ u.h := rfl

theorem approximation (N J : ℕ) (θ ε : ℝ) :
    w746401 N J θ ε ↔
      ∃ (t : Fin J → w737099 N) (Z : (Fin 4 → Fin (2 ^ N)) → ℤ), ∀ x,
        |θ * (if x 0 = x 2 ∧ x 1 = x 3 then (1 : ℝ) else 0) -
          ∑ j, (t j).v080867 x - Z x| ≤ ε := by
  simp only [w746401, w747749, apply_ite Int.cast, Int.cast_one, Int.cast_zero]

theorem frequent :
    w026558 ↔ ∃ (δ : ℝ) (C : ℕ), 0 < δ ∧ ∃ᶠ N : ℕ in Filter.atTop,
      ∀ J : ℕ, (J : ℝ) ≤ 2 ^ (δ * N) →
        ¬ w746401 N J (1 / 2 ^ (C * N)) (1 / 2 ^ (2 * C * N)) := Iff.rfl

-- Whether C may be zero is decided by the predicate, not an extra hypothesis.
theorem zero_phase_exponent (N : ℕ) : w746401 N 0 1 1 := by
  refine ⟨Fin.elim0, w747749 N, ?_⟩
  intro x
  simp

#print w357961.w746401
#print w357961.w026558
#print axioms cycle_value
#print axioms approximation
#print axioms frequent
#print axioms zero_phase_exponent
end ExistenceAudit
