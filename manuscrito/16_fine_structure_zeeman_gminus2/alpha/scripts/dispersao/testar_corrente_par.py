"""A3: leitura inclusiva e coerente do mesmo par. Classes 2, 3 e 6."""
import numpy as np
from testar_traco_triplo import tripod
from testar_resposta_dispersiva_opal import ALPHA, CE, DATA, MASSES, mode, response


def displaced(lo, hi, gap):
    # Hipótese: o espectro correlacionado se desloca em energia de repouso.
    # s' = (sqrt(s)+gap)^2, conserva rho(s) ds, com subtração em zero.
    from scipy.integrate import quad
    from math import exp, expm1, sqrt, pi
    def integral(m, tol):
        def integrand(t):
            v = sqrt(-expm1(-t))
            z = exp(-t/2)/(2*m)
            a = (1+gap*z)**2
            return v*(3-v*v)/(6*pi)*(hi-lo)*z*z/((a+lo*z*z)*(a+hi*z*z))
        return quad(integrand, 0, np.inf, epsabs=tol, epsrel=tol, limit=300)[0]
    base = response(lo, hi, tc=0.)
    a, b = [sum(integral(m, tol) for m in MASSES) for tol in (1e-8, 1e-12)]
    assert abs(a-b) < 1e-7 and 0 <= b <= base+1e-10
    if gap == 0:
        assert abs(base-b) < 1e-10
    return base + 5/3*(4/9*base + 2/9*b)


I = np.eye(3)
J = I / np.sqrt(3)
P, _ = tripod(0)


def weights(x):
    amp = np.vdot(J, x)
    rest = x - amp*J
    inc = np.vdot(x, x).real
    coh = abs(amp)**2
    other = np.vdot(rest, rest).real
    assert abs(inc-coh-other) < 1e-13
    return np.array([inc, coh, other])


def orbit(n):
    # Conjugações por deslocamento e fases discretas: média exata de matrizes.
    out = []
    for k in range(n):
        phases = np.exp(2j*np.pi*k*np.arange(3)/n)
        for shift in range(3):
            u = np.roll(I, shift, axis=0) @ np.diag(phases)
            p = u @ P @ u.conj().T
            x = p @ J @ p
            np.testing.assert_allclose(weights(x), [2/3, 4/9, 2/9],
                                       rtol=0, atol=1e-13)
            out.append(x)
    avg = np.mean(out, axis=0)
    np.testing.assert_allclose(avg, 2*J/3, rtol=0, atol=1e-13)
    return np.mean([weights(x) for x in out], axis=0), weights(avg)


if __name__ == "__main__":
    for n in (3, 6, 12, 24):
        inc, avg = orbit(n)
        print(n, inc, avg)
    # Recombina amplitudes, não probabilidades já projetadas no singleto.
    common = (I-P) @ J @ (I-P)
    relative = P @ J @ P
    np.testing.assert_allclose(common+relative, J, atol=1e-14)
    print("comum", weights(common), "livre", weights(common+relative))
    for label, tc in (("livre", weights(J)[0]), ("inclusiva", inc[0]),
                      ("coerente", avg[0])):
        values = [response(lo, hi, tc=tc)*(ALPHA*1e5 if name == "OPAL" else 1)
                  for name, lo, hi, *_ in DATA]
        r = response(0, 91.1876**2, tc=tc)
        print(label, *(f"{x:.8f}" for x in
                       (tc, *values, 1/ALPHA-r, CE/(1-ALPHA*r))))
    for gap in (0., *MASSES):
        values = [displaced(lo, hi, gap)*(ALPHA*1e5 if name == "OPAL" else 1)
                  for name, lo, hi, *_ in DATA]
        r = displaced(0, 91.1876**2, gap)
        print("gap GeV", gap, *(f"{x:.8f}" for x in
                               (*values, 1/ALPHA-r, CE/(1-ALPHA*r))))
