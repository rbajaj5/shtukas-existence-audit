import P.M14770
import P.M27266
import P.M30167

open w357961 w439130.w906888
namespace ExistenceAudit

theorem comparison : w873584 :=
  v810778.w423685.w481863.w284285

theorem certificate : Nonempty w039973 :=
  w303269.w549186 comparison

theorem binary : Nonempty v827334 :=
  certificate.elim v174784.v452872

theorem arithmetic : Nonempty v746865 :=
  binary.elim w811547

-- This is the numerical condition. It ranges over the algebraic closure.
theorem frobenius_test (A : v746865) :
    w347031 A ↔
    ∀ (p : Nat.Primes) {ι κ : Type} [Fintype ι] [Fintype κ]
      (t : Matrix κ ι (w637941 p)) (S : A.M.Sub ι),
      w322504.w553964 (M := (A.res p).M) ((A.red p S).map (t.map (fun x => x ^ (p : ℕ)))) =
      w322504.w553964 (M := (A.res p).M) ((A.red p S).map t) := Iff.rfl

-- The rational model, prime models and specialization are unchanged by replacement.
theorem preserved (A : v746865) :
    A.w905805.tow058570 = A.tow058570 ∧ A.w905805.pl = A.pl ∧
    @v746865.w199037 A.w905805 = @v746865.w199037 A := ⟨rfl, rfl, rfl⟩

-- The replacement conclusion keeps the data, including the actions at primes.
-- HEq permits dependent field types which mention the underlying object.
theorem replacement (A : v746865) :
    ∃ B : v746865, w347031 B ∧ B.tow058570 = A.tow058570 ∧
      HEq B.pl A.pl ∧ HEq (@v746865.w199037 B) (@v746865.w199037 A) ∧
      HEq B.w167406 A.w167406 :=
  ⟨A.w905805, w391135 A, rfl, HEq.rfl, HEq.rfl, HEq.rfl⟩

theorem exists_expanded : ∃ A : v746865, w347031 A := w487609 arithmetic

-- The exact subterm supplied to the downstream consumer, isolated from that consumer.
theorem exists_original : ∃ A : v746865, w347031 A :=
  w487609 (w439130.G.w148654.elim w811547)

#print w357961.v810778.w423685
#print w357961.w873584
#print w357961.w303269
#check w357961.Flat.v951689
#print w357961.w039973
#check w357961.w303269.w549186
#print w357961.w026558.w549186
#print w357961.v174784.v452872
#print w439130.G.w148654
#print w357961.w811547
#print w439130.w906888.w347031
#print w357961.v746865.w905805
#print w439130.w906888.w391135
#print w439130.w906888.w487609
#print replacement
#print exists_expanded
#print exists_original
#print axioms w357961.v816579.w091369
#print axioms w357961.v816579.w761452
#print axioms w357961.v810778.v211985
#print axioms w357961.v810778.w423685
#print axioms w357961.w026558.w481863
#print axioms w357961.w219943.w284285
#print axioms w357961.Flat.v951689
#print axioms w357961.w303269.w549186
#print axioms w357961.w026558.w549186
#print axioms w357961.v174784.w786512
#print axioms w357961.v174784.w994856
#print axioms w357961.v174784.w666273
#print axioms w357961.v174784.v452872
#print axioms w439130.G.w148654
#print axioms w357961.w811547
#print axioms w439130.w906888.w455497
#print axioms w439130.w906888.w074383
#print axioms w439130.w906888.w928681
#print axioms w357961.v746865.w905805
#print axioms w439130.w906888.w391135
#print axioms w439130.w906888.w487609
#print axioms comparison
#print axioms certificate
#print axioms binary
#print axioms arithmetic
#print axioms frobenius_test
#print axioms preserved
#print axioms replacement
#print axioms exists_expanded
#print axioms exists_original

end ExistenceAudit
