module
import P.M91195
import P.M19771
import P.M27339

open w357961 w357961.v174784

namespace ExistenceAudit

-- Quantifier order: choose the global family Z and all local heights once.
-- The finite prime set and epsilon occur only inside the last conjunct.
theorem simultaneous_heights :
    ∃ (C : w039973) (Z : w525525 C.F) (Δ : ℕ → w473935 w656522),
      w988133 w142571.v887503 (w445076 Z.F) Δ ∧
      ∀ {ρ κ : Type} [Fintype ρ] [DecidableEq ρ] [Fintype κ]
        (s : w911996 w656522 ρ κ), s.v225906 w142571.v887503 →
        ∀ (P : Finset ℕ), (∀ ℓ ∈ P, ℓ.Prime) → ∀ ε > 0, ∃ sh w,
          w049128 (w445076 Z.F) s sh ∧ w492976 s.v sh w ∧
          (∑ ℓ ∈ P, Real.log ℓ * (w445076 Z.F s - Δ ℓ s)) ≤ w082968 s.v w + ε := by
  obtain ⟨C⟩ := v810778.w423685.w549186
  obtain ⟨Z⟩ := w786512 C.F (C.w475112 _ C.mem)
  obtain ⟨Δ,h⟩ := w994856 C Z
  exact ⟨C,Z,Δ,h,@h.star⟩

theorem binary_from_heights : Nonempty v827334 := by
  obtain ⟨_,Z,Δ,h,_⟩ := simultaneous_heights
  exact ⟨⟨Z.M,Z.mass,Z.F,Z.move,Z.normal,Z.add,Z.prod,Δ,h⟩⟩

#print axioms simultaneous_heights
#print axioms binary_from_heights
#print axioms w357961.v174784.w786512
#print axioms w357961.v174784.w994856
#print axioms w357961.v174784.w666273
#print axioms w357961.v174784.v452872

end ExistenceAudit
