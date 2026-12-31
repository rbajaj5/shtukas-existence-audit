module
import P.M91195
import P.M19771
import P.M27339
import all P.M27266

open w357961
namespace ExistenceAudit

-- Theorem 5.6(i) without importing P.M14770 or P.M30167.
theorem arithmetic_from_bound (h : w026558) : Nonempty v746865 := by
  obtain ⟨C⟩ := h.w549186
  obtain ⟨B⟩ := v174784.v452872 C
  exact w811547 B

theorem arithmetic_alone : Nonempty v746865 :=
  arithmetic_from_bound v810778.w423685

-- Model inclusion for integer images, and exactly the stated error bound.
theorem reduction_error (A : v746865) (p : Nat.Primes) {ι κ : Type}
    [Fintype ι] [Fintype κ] (t : Matrix κ ι ℤ) (S : A.M.Sub ι) :
    (A.red p S).map (w837720 _ t) ≤ A.red p (S.map (w837720 ℚ t)) ∧
    (A.res p).M.rel (A.red p (S.map (w837720 ℚ t)))
      ((A.red p S).map (w837720 _ t)) ≤
    (A.pl p).T.rel (A.w199037 p (S.map (w837720 ℚ t))) ((A.w199037 p S).map t) :=
  A.w738573 p t S

#print w357961.w811547
#print w357961.v746865.w626813
#print axioms w357961.v359527.w909562
#print axioms w357961.w811547
#print axioms arithmetic_from_bound
#print axioms arithmetic_alone
#print axioms reduction_error
end ExistenceAudit
