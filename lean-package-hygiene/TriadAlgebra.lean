-- SPDX-License-Identifier: CC0-1.0
-- Standalone zero-Mathlib Lean 4 formalization of Prof. Fred Y. Ye's Triad Algebra
-- Grounded in: Fred Y. Ye (2019), "Triad Philosophy: An Initiative Idea for Merging Western and Eastern Thoughts",
-- Philosophy Study 9(8): 445-451, doi:10.17265/2159-5313/2019.08.002

namespace DaKES.TriadAlgebra

/-- Non-symmetric triadic truth/evaluation states (+1 = holds/inhabited, 0 = open/undecided, -1 = refuted). -/
inductive Ternary : Type
  | neg  : Ternary  -- -1
  | zero : Ternary  --  0
  | pos  : Ternary  -- +1
  deriving DecidableEq, Repr

namespace Ternary

def toInt : Ternary → Int
  | neg  => -1
  | zero => 0
  | pos  => 1

/-- Binary operator '+' (join / max on {-1, 0, +1}). -/
def add : Ternary → Ternary → Ternary
  | pos,  _    => pos
  | _,    pos  => pos
  | zero, _    => zero
  | _,    zero => zero
  | neg,  neg  => neg

/-- Binary operator '*' (meet / min on {-1, 0, +1}). -/
def mul : Ternary → Ternary → Ternary
  | neg,  _    => neg
  | _,    neg  => neg
  | zero, _    => zero
  | _,    zero => zero
  | pos,  pos  => pos

/-- Ternary relational operator 'R' (Ye 2019, p. 446):
      R | +1  0 -1
     +1 | -1 -1  0
      0 | -1  0 +1
     -1 |  0 +1 +1  -/
def relR : Ternary → Ternary → Ternary
  | pos,  pos  => neg
  | pos,  zero => neg
  | pos,  neg  => zero
  | zero, pos  => neg
  | zero, zero => zero
  | zero, neg  => pos
  | neg,  pos  => zero
  | neg,  zero => pos
  | neg,  neg  => pos

/-- Negation involution recovered from the anti-diagonal / zero-paired channel of R. -/
def negOp (a : Ternary) : Ternary := a.relR .zero

theorem add_comm (a b : Ternary) : a.add b = b.add a := by
  cases a <;> cases b <;> rfl

theorem mul_comm (a b : Ternary) : a.mul b = b.mul a := by
  cases a <;> cases b <;> rfl

theorem relR_comm (a b : Ternary) : a.relR b = b.relR a := by
  cases a <;> cases b <;> rfl

theorem add_assoc (a b c : Ternary) : (a.add b).add c = a.add (b.add c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem mul_assoc (a b c : Ternary) : (a.mul b).mul c = a.mul (b.mul c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem add_idem (a : Ternary) : a.add a = a := by
  cases a <;> rfl

theorem mul_idem (a : Ternary) : a.mul a = a := by
  cases a <;> rfl

theorem mul_add_distrib (a b c : Ternary) : a.mul (b.add c) = (a.mul b).add (a.mul c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem add_mul_distrib (a b c : Ternary) : a.add (b.mul c) = (a.add b).mul (a.add c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem relR_add_distrib (a b c : Ternary) : a.relR (b.add c) = (a.relR b).mul (a.relR c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem relR_mul_distrib (a b c : Ternary) : a.relR (b.mul c) = (a.relR b).add (a.relR c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem relR_diag_involutive (a : Ternary) : ((a.relR a).relR (a.relR a)) = a := by
  cases a <;> rfl

theorem negOp_involutive (a : Ternary) : a.negOp.negOp = a := by
  cases a <;> rfl

/-- Standard total ordering `-1 <= 0 <= +1` preserves monotony of `+` and `*` and antitonicity of `R`. -/
def le (a b : Ternary) : Prop := a.toInt ≤ b.toInt

theorem add_monotone (a1 a2 b1 b2 : Ternary) (ha : le a1 a2) (hb : le b1 b2) :
    le (a1.add b1) (a2.add b2) := by
  cases a1 <;> cases a2 <;> cases b1 <;> cases b2 <;> simp_all [le, toInt, add]

theorem mul_monotone (a1 a2 b1 b2 : Ternary) (ha : le a1 a2) (hb : le b1 b2) :
    le (a1.mul b1) (a2.mul b2) := by
  cases a1 <;> cases a2 <;> cases b1 <;> cases b2 <;> simp_all [le, toInt, mul]

theorem relR_antitone (a1 a2 b1 b2 : Ternary) (ha : le a1 a2) (hb : le b1 b2) :
    le (a2.relR b2) (a1.relR b1) := by
  cases a1 <;> cases a2 <;> cases b1 <;> cases b2 <;> simp_all [le, toInt, relR]

end Ternary

end DaKES.TriadAlgebra

#print axioms DaKES.TriadAlgebra.Ternary.add_comm
#print axioms DaKES.TriadAlgebra.Ternary.mul_add_distrib
#print axioms DaKES.TriadAlgebra.Ternary.relR_add_distrib
#print axioms DaKES.TriadAlgebra.Ternary.relR_mul_distrib
#print axioms DaKES.TriadAlgebra.Ternary.relR_diag_involutive
#print axioms DaKES.TriadAlgebra.Ternary.negOp_involutive
#print axioms DaKES.TriadAlgebra.Ternary.add_monotone
#print axioms DaKES.TriadAlgebra.Ternary.mul_monotone
#print axioms DaKES.TriadAlgebra.Ternary.relR_antitone
