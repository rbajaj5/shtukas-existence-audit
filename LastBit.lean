import Std

namespace LastBit

def e (u v : Bool) : Int := if u = v then 1 else 0

def eps (u v : Bool) : Int := (if v then 1 else 0) - (if u then 1 else 0)

def bond (f g : Bool → Int) := f false * g false + f true * g true

-- The first term doubles a and b. The second doubles c and d.
theorem two_terms : ∀ x y z w : Bool,
    e x z * e y w =
    bond (e x) (e y) * bond (e z) (e w) +
    bond (e x) (fun c => eps c w) * bond (e z) (fun d => eps d y) := by
  decide

theorem sign : ∀ x y : Bool, eps x y = -1 ∨ eps x y = 0 ∨ eps x y = 1 := by
  decide

#print axioms two_terms
#print axioms sign

end LastBit
