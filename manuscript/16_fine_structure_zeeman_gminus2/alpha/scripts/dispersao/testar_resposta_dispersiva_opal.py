"""A3: duas integrais por modo, Q² espacial em GeV². Classes 2, 3 e 6."""
from math import exp, expm1, log1p, pi, sqrt

from scipy.integrate import quad


CE = (pi**5 / 1920)**0.25
ALPHA = CE * 9 / (8 * pi**4)
MASSES = (0.00051099895, 0.1056583755, 1.77686)  # GeV, redução leptônica
TC = 2 / 3
DATA = (
    ("OPAL", 1.81, 6.07, 440, sqrt(58**2 + 43**2 + 30**2)),
    ("L3 baixo", 2.1, 6.25, 0.78, 0.26),
    ("L3 alto", 12.25, 3434, 3.80, 1.29),
)


def mode(lo, hi, mass, scalar, spectral, tol):
    """P(hi)-P(lo), carga unitária. Subtração antes de integrar."""
    m2 = mass**2
    if spectral:
        def integrand(t):
            v = sqrt(-expm1(-t))
            rho = v**3 / (12*pi) if scalar else v*(3-v*v) / (6*pi)
            z = exp(-t) / (4*m2)
            return rho * (hi-lo)*z / ((1+hi*z)*(1+lo*z))
        end = float("inf")
    else:
        def integrand(y):
            x = y**4 / 2  # simetria x <-> 1-x, refina a extremidade
            u = x*(1-x)
            weight = (1-2*x)**2 / (4*pi) if scalar else 2*u/pi
            return 4*y**3 * weight * log1p((hi-lo)*u / (m2+lo*u))
        end = 1
    return quad(integrand, 0, end, epsabs=tol, epsrel=tol, limit=300)[0]


def response(lo, hi, scalar=False, tc=TC):
    total = 0
    for mass in MASSES:
        values = [mode(lo, hi, mass, scalar, spectral, tol)
                  for tol in (1e-8, 1e-12) for spectral in (False, True)]
        assert abs(values[-1]-values[-2]) < 1e-10
        assert max(values)-min(values) < 1e-7
        total += values[-1]
    return (1+5*tc/3)*total


if __name__ == "__main__":
    print(f"C_E={CE:.12f}  1/alpha_E={1/ALPHA:.12f}")
    for scalar in (False, True):
        print("escalar" if scalar else "Dirac")
        for name, lo, hi, obs, err in DATA:
            scale = ALPHA*1e5 if name == "OPAL" else 1
            pred = scale*response(lo, hi, scalar)
            print(f"{name}: {pred:.8f}   desvio={(pred-obs)/err:+.4f} sigma")
        r = response(0, 91.1876**2, scalar)
        print(f"R={r:.12f}   inverso={1/ALPHA-r:.12f}   C_ap={CE/(1-ALPHA*r):.12f}")
    for tc in (0, TC, 1):
        print(f"T_C={tc:.6f}  OPAL={1e5*ALPHA*response(1.81, 6.07, tc=tc):.6f}")
