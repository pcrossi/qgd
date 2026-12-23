"""A3: controle fenomenológico com polos e contínuo. Classes 2, 3 e 6."""
from math import log1p, pi, sqrt
from scipy.integrate import quad
from testar_dispersao_hidrogenio import ALPHA, CE, DATA, H, K, MASSES, mode

# Tabela II, arXiv:0907.5310. M em GeV, largura eletrônica em keV.
POLES = ((0.77549, 7.04), (0.78265, 0.60), (1.019455, 1.27),
         (3.096916, 5.55), (9.46030, 1.340))
GROUPS = ((2., POLES[:3]), (4/3, POLES[3:4]), (1/3, POLES[4:]))


def spectrum(tc, onset):
    poles, steps = [], []
    for weight, group in GROUPS:
        for mass, width in group:
            poles.append((mass**2, 3*mass*width*1e-6/ALPHA**2))
        if tc:
            steps.append(((onset*group[-1][0])**2, tc*weight/(3*pi)))
    return poles, steps


def run(tc, onset):
    poles, steps = spectrum(tc, onset)

    def interval(a, b):
        lep = sum(mode(a, b, m, False, True, 1e-12) for m in MASSES)
        peak = sum(w*(b-a)/((s+a)*(s+b)) for s, w in poles)
        tail = sum(c*log1p((b-a)/(s+a)) for s, c in steps)
        for s, c in steps:
            # t = s_limiar / s
            for tol in (1e-8, 1e-12):
                val = quad(lambda t: s*(b-a)/((s+a*t)*(s+b*t)), 0, 1,
                           epsabs=tol, epsrel=tol)[0]
                assert abs(val-log1p((b-a)/(s+a))) < 1e-7
        return lep + peak + tail

    def shift(n, tol):
        # n=2 : diferença 2S-2P.
        def f(z):
            return 1/(1+2*z)**2 if n == 1 else 1/(8*(1+z)**4)
        peak = sum(w/s**2*f(K/sqrt(s)) for s, w in poles)
        tail = sum(c/s*quad(lambda x: 2*x*f(K*x/sqrt(s)), 0, 1,
                            epsabs=tol, epsrel=tol)[0] for s, c in steps)
        return -4*ALPHA**2*K**3*(peak+tail)/H/1000

    shifts = [shift(n, 1e-12) for n in (1, 2)]
    assert all(abs(shift(n, 1e-8)-shifts[n-1]) < 1e-9 for n in (1, 2))
    data = [interval(a, b)*(ALPHA*1e5 if name == "OPAL" else 1)
            for name, a, b, *_ in DATA]
    r = interval(0, 91.1876**2)
    print(f"T={tc:.3f} b={onset}", *(f"{x:.6f}" for x in
          (*shifts, *data, 1/ALPHA-r, CE/(1-ALPHA*r))))


if __name__ == "__main__":
    run(0, 1)
    for t in (2/3, 1):
        for b in (1., 1.25, 1.5):
            run(t, b)
