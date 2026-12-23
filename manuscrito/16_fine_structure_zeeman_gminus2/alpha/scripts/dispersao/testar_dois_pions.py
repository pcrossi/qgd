"""A3: banda de dois píons no lugar do polo rho. Classes 2, 3, 6."""
from math import acosh, log1p, pi, sqrt
from scipy.integrate import quad
from testar_dispersao_hidrogenio import MPI
from testar_espectro_mesons import ALPHA, CE, DATA, H, K, MASSES, mode, spectrum


def density(s, m, width):
    """Gounaris–Sakurai, uma ressonância, s físico em GeV²."""
    def k(x):
        return sqrt(x/4-MPI**2)

    def h(x):
        return 2*k(x)*acosh(sqrt(x)/(2*MPI))/(pi*sqrt(x))

    p = k(m*m)
    h0 = h(m*m)
    dh = h0*(1/(8*p*p)-1/(2*m*m))+1/(2*pi*m*m)
    d = (3*MPI**2/p**2*acosh(m/(2*MPI))+m/(2*p)-MPI**2*m/p**3)/pi
    f = width*m*m/p**3*(k(s)**2*(h(s)-h0)+(m*m-s)*p*p*dh)
    running = width*m/sqrt(s)*(k(s)/p)**3
    ff = (m*m+d*m*width)/complex(m*m-s+f, -m*running)
    return (2*k(s)/sqrt(s))**3*abs(ff)**2/(12*pi)


def evaluate(tc, onset, rule, tol, width=0.1474, *, profile=density):
    poles, steps = spectrum(tc, onset)
    (s0, w0), rest = poles[0], poles[1:]
    # sigma(pico) = 12 pi B_ee / M² para B_pipi=1.
    target = w0/(pi*sqrt(s0)*width)
    slope = (sqrt(target/profile(s0, sqrt(s0), width))-1)/s0 if rule == "peak" else 0.
    def shape(s):
        return profile(s, sqrt(s0), width)*(1+slope*s)**2
    if rule == "peak":
        assert abs(shape(s0)-target) < 1e-13
    def band(kernel):
        return quad(lambda s: shape(s)*kernel(s),
                    4*MPI**2, steps[0][0], points=[s0],
                    epsabs=tol, epsrel=tol)[0]

    area = band(lambda s: 1.)
    def integral(kernel):
        rho = w0*kernel(s0) if rule == "pole" else band(kernel)
        if rule == "area":
            rho *= w0/area
        return rho + sum(w*kernel(s) for s, w in rest)

    def interval(a, b):
        lep = sum(mode(a, b, m, False, True, tol) for m in MASSES)
        tail = sum(c*log1p((b-a)/(s+a)) for s, c in steps)
        return lep+tail+integral(lambda s: (b-a)/((s+a)*(s+b)))

    def atom(n):
        def form(z):
            return 1/(1+2*z)**2 if n == 1 else 1/(8*(1+z)**4)
        tail = sum(c/s*quad(lambda x: 2*x*form(K*x/sqrt(s)), 0, 1,
                            epsabs=tol, epsrel=tol)[0] for s, c in steps)
        low = integral(lambda s: form(K/sqrt(s))/s**2)
        return -4*ALPHA**2*K**3*(low+tail)/H/1000

    data = [interval(a, b)*(ALPHA*1e5 if name == "OPAL" else 1)
            for name, a, b, *_ in DATA]
    r = interval(0, 91.1876**2)
    return area/w0, atom(1), atom(2), *data, 1/ALPHA-r, CE/(1-ALPHA*r)


if __name__ == "__main__":
    for tc in (2/3, 1):
        for onset in (1, 1.25, 1.5):
            for rule in ("pole", "area", "GS", "peak"):
                coarse, fine = [evaluate(tc, onset, rule, t) for t in (1e-8, 1e-12)]
                assert max(abs(a-b)/max(1, abs(b)) for a,b in zip(coarse,fine)) < 1e-7
                if (tc, onset, rule) == (1, 1, "pole"):
                    assert abs(fine[1]+3.248443) < 1e-6
                print(f"{tc:.3f} {onset} {rule}", *(f"{x:.6f}" for x in fine))
    for width in (0.1466, 0.1482):
        print(width, evaluate(1, 1, "peak", 1e-12, width))
