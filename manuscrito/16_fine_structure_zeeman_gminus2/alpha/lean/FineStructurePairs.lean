import Std
open Lean.Grind

namespace A3

-- Identidades polinomiais com denominadores eliminados.
-- s² = 5, K± = (1 ± s)/16. O certificado vale antes de substituir s.
theorem pairCertificate {R : Type} [CommRing R] (s : R) :
    5 * ((1+s)^4 + (1-s)^4) - 560 =
      10 * (s^2 - 5) * (s^2 + 11) := by
  grind

theorem pairScale {R : Type} [CommRing R] (s : R) (hs : s^2 = 5) :
    5 * ((1+s)^4 + (1-s)^4) = 560 := by
  have h := pairCertificate s
  rw [hs] at h
  grind

theorem denominator : 560 * 4096 = 35 * 16^4 := by decide

-- p e q representam P₂(t) e P₂(u); multiplicamos o núcleo por quatro.
theorem parity {R : Type} [CommRing R] (p q t u : R) :
    (p-t)*(q-u) + (p+t)*(q+u) + 4*p*q = 6*p*q + 2*t*u := by
  grind

theorem chamberCount : 2^4 * 120 = 1920 ∧ 2^3 * 24 = 192 := by decide

theorem haarMoment {R : Type} [CommRing R] (a b : R)
    (rotation : 4*a = 2*a + 6*b) (norm : 4*a + 12*b = 1) :
    8*a = 1 := by
  grind

theorem pentagon {R : Type} [CommRing R] (u : R)
    (root : u^2 + u - 1 = 0) : 2*u*(2+u) = 2+2*u := by
  grind

-- Nota 06: duas vezes cada polinômio condicionado, com t=2x-1.
theorem conditioned {R : Type} [CommRing R] (x : R) :
    let t := 2*x-1
    let p := 6*x^2-6*x+1
    2*(1-4*x+3*x^2) = p-t ∧
    2*(1-4*(1-x)+3*(1-x)^2) = p+t ∧
    6*x*(1-x)-1 = -p ∧ 2*p = 3*t^2-1 := by
  dsimp
  grind

theorem powerStep {R : Type} [CommRing R] (a b : R) (n : Nat) :
    a^(n+2)+b^(n+2) =
    (a+b)*(a^(n+1)+b^(n+1))-a*b*(a^n+b^n) := by
  simp only [Semiring.pow_succ]
  grind

-- Nota 08: resto exato, antes de majorar para y ≥ 0.
theorem fourthRootResidual {R : Type} [CommRing R] (y : R) :
    (1+y)^4-1-4*y = y^2*(6+4*y+y^2) := by
  grind

end A3
