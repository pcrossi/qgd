"""Teste IR da redução leptônica: potencial de par no H pontual, primeira ordem. Classes 2,3,6."""
from math import pi, sqrt
from scipy.integrate import quad
from testar_resposta_dispersiva_opal import ALPHA, CE, DATA, MASSES, mode

MP = 0.93827208816  # GeV
MPI = 0.13957039  # GeV, controle externo
H = 4.135667696e-24  # GeV s
MU = MP*MASSES[0]/(MP+MASSES[0])
K = MU*ALPHA


def atom(m, tol):
    # v = sqrt(1-4m²/s); d rho ponderado pelo Green de Yukawa.
    def integrand(v):
        z = K*sqrt(1-v*v)/(2*m)
        weight = v*v*(3-v*v)/(3*pi)
        return weight/(1+2*z)**2, weight/(8*(1+z)**4)
    scale = -ALPHA**2*K**3/(m*m*H)
    return [scale*quad(lambda v: integrand(v)[j], 0, 1,
                       epsabs=tol, epsrel=tol)[0] for j in (0, 1)]


def run(name, masses, fraction):
    def interval(lo, hi):
        def total(ms):
            return sum(mode(lo, hi, m, False, True, 1e-12) for m in ms)
        return total(MASSES)+5/3*fraction*total(masses)
    shift = [5/3*fraction*sum(atom(m, 1e-12)[j] for m in masses) for j in (0, 1)]
    lep = [interval(lo, hi)*(ALPHA*1e5 if label == "OPAL" else 1)
           for label, lo, hi, *_ in DATA]
    r = interval(0, 91.1876**2)
    print(name, *(f"{v:.8f}" for v in
                  (*shift, *lep, 1/ALPHA-r, CE/(1-ALPHA*r))))


if __name__ == "__main__":
    for m in (*MASSES, MPI):
        fine = atom(m, 1e-12)
        print("massa GeV, Hz, mudança relativa", m, fine,
              max(abs(a/b-1) for a,b in zip(atom(m, 1e-9), fine)))
        assert all(abs(a/b-1)<1e-7 for a,b in zip(atom(m, 1e-9), fine))
        contact = -4*ALPHA**2*K**3/(15*pi*m*m*H)
        assert 1/(1+K/m)**2 <= fine[0]/contact <= 1
        assert 1/(1+K/(2*m))**4 <= 8*fine[1]/contact <= 1
    run("redução leptônica", MASSES, 2/3)
    run("coerente", MASSES, 4/9)
    run("piso pi", tuple(max(m, MPI) for m in MASSES), 2/3)
