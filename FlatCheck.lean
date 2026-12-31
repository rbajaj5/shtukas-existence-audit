module
import P.M91195
import P.M19771

open w357961

namespace ExistenceAudit

theorem arbitrary_threshold : w724855.v233276.mem = Set.univ := rfl

theorem separation :
    ∃ F : v412880 (Fin 4), F.v974137 w724855.v233276 ∧
      max (F.d 0 1 + F.d 2 3) (F.d 0 3 + F.d 1 2) < F.d 0 2 + F.d 1 3 :=
  v810778.w423685.w481863

theorem plane : w873584 :=
  w219943.w284285 (O := w724855.v233276) separation

theorem minorant (F : Flat) :
    ∃ G : Flat, G.w735106 ∧ (∀ x, G.val x ≤ F.val x) ∧
      ∀ O, F.v974137 O → G.v974137 O := F.v951689

-- Refinement of M59042, retaining the family as part of the conclusion.
-- The bare type of w039973 does not require comparison of all members.
theorem family :
    ∃ C : w039973, C.K = w474805 ∧ C.F.v974137 w724855.v233276 := by
  obtain ⟨P,hP⟩ := plane
  obtain ⟨Q,qhom,_,preserves⟩ := minorant P
  have cl : IsClosed w474805 := (w065526 _).inter w197024
  obtain ⟨F,hF,minF⟩ := w389242 cl ⟨Q,preserves _ hP,qhom⟩
  refine ⟨⟨w474805, cl, fun _ hx => hx.2, F, hF, minF, ?_⟩, rfl, hF.1⟩
  intro L δ κ hL hd hk
  obtain ⟨c,estimate⟩ := w131036 F hF L δ (κ / 2) hL hd (half_pos hk)
  refine ⟨c, ?_⟩
  intro x N v s H S hx nz hy one box hp test congruences
  obtain ⟨A,hA,_,e⟩ := w048932.w185712.v720589 (T := x.T) (y := x.y) box
  have bound := estimate (w156992 (fun z : ∀ u, A u => x.T fun u => z u) x.y) N v _ _
    (fun z => hx _) (e.1.v163401.v915263 nz) hy one
    (by simpa [w048932.v818434] using hA)
    (fun G hG close => (test G hG close).trans_eq (G.congr e x.y))
    ((congruences.w672134 hx hp (half_pos hk)).v243971 A)
  nlinarith

#print axioms separation
#print axioms plane
#print axioms minorant
#print axioms family
#print axioms w357961.w026558.w549186
#print axioms w357961.w303269.w549186

end ExistenceAudit
