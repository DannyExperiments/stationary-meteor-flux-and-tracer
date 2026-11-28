import Std

namespace Meteor

/-- Squared mass of the reverse averaging weights. -/
def energy : List Rat → Rat
  | [] => 0
  | a :: t => a*a + energy t

theorem energy_nonnegative (p : List Rat) : 0 ≤ energy p := by
  induction p with
  | nil => decide
  | cons a t ih =>
    have sq : 0 ≤ a*a := by
      by_cases h : 0 ≤ a
      · exact Rat.mul_nonneg h h
      · have := Rat.mul_nonneg (show 0 ≤ -a by grind) (show 0 ≤ -a by grind)
        grind
    simp only [energy]
    grind

theorem energy_perm {p q : List Rat} (perm : p.Perm q) : energy p = energy q := by
  induction perm with
  | nil => rfl
  | cons _ _ ih => simp [energy, ih]
  | swap => simp only [energy]; grind
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- A history records the signed increments as pairs of coordinates are averaged.
Coordinates can be relabeled between steps because the energy is symmetric. -/
inductive History : List Rat → List Rat → List Rat → Prop
  | stop (p) : History p [] p
  | next {p tail increments q} (a b : Rat) (present : p.Perm (a :: b :: tail))
      (rest : History (((a+b)/2) :: ((a+b)/2) :: tail) increments q) :
      History p (((a-b)/2) :: increments) q

theorem telescoping {p increments q} (h : History p increments q) :
    2 * energy increments + energy q = energy p := by
  induction h with
  | stop => simp only [energy]; grind
  | next a b present _ ih =>
    rw [energy_perm present]
    simp only [energy] at ih ⊢
    grind

theorem quadratic_budget {p increments q} (h : History p increments q)
    (initial : energy p = 1) : energy increments ≤ 1/2 := by
  have conservation := telescoping h
  have nonneg := energy_nonnegative q
  grind

/- The ordered-tracer localization argument needs only which side of the
label each boundary lies on. This works for real positions, including equal
successive boundaries and a label exactly at the included endpoint. -/
section Tracer
variable {X : Type} [LE X] [LT X] [Std.IsLinearOrder X] [Std.LawfulOrderLT X]

theorem boundary_events (B : Int → X) (y : X) (site m r : Int)
    (mono : ∀ i j, i ≤ j → B i ≤ B j)
    (left : B site ≤ y) (right : y < B (site+1)) :
    (site > m+r → B (m+r+1) ≤ y) ∧ (site < m-r → y < B (m-r)) := by
  constructor
  · intro h
    have bound := mono (m+r+1) site (by omega)
    exact Std.le_trans bound left
  · intro h
    have bound := mono (site+1) (m-r) (by omega)
    grind
end Tracer

end Meteor
#print axioms Meteor.quadratic_budget
#print axioms Meteor.boundary_events
