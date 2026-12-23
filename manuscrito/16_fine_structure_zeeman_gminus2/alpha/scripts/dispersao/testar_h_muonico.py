"""H e H muônico. Energias 2P-2S em meV; espectro fixo nos dois átomos."""
from math import exp, sqrt
from unittest.mock import patch
from scipy.integrate import quad
import testar_dispersao_hidrogenio as h
import testar_dois_pions as pi


def evaluate(lepton, tol, radius=.84):
    k = h.ALPHA * lepton * h.MP / (lepton + h.MP)
    with patch.object(h, "K", k), patch.object(pi, "K", k):
        # O elétron continua sendo o primeiro limiar, mesmo com múon ligado.
        pairs = [-h.atom(m, tol)[1]*h.H*1e12 for m in h.MASSES]
        band = -pi.evaluate(1, 1, "peak", tol)[2]*h.H*1e15
    rp = radius / .1973269804
    contact = -h.ALPHA*k**3*rp**2/12*1e12
    # G_E=(1+Q²/L²)^(-2); t=L*r. Diferença das densidades 2S e 2P.
    L = sqrt(12)/rp
    def integrand(t):
        x = k*t/L
        return t*(1+t/2)*exp(-t-x)*(1-x+x*x/6)
    dipole = contact*quad(integrand, 0, float("inf"), epsabs=tol, epsrel=tol)[0]/2
    assert abs(dipole/contact-(1+k/L)**(-5)) < 1e-8
    return k, pairs[0], sum(pairs)*10/9, band, contact, dipole


if __name__ == "__main__":
    rows = []
    for name, m in zip(("H", "muH"), h.MASSES[:2]):
        a,b = [evaluate(m,t) for t in (1e-8,1e-12)]
        err = max(abs(x/y-1) for x,y in zip(a,b))
        assert err < 1e-7
        print(name,*("%.10g"%x for x in b),"err",err)
        rows.append(b)
    a,b = rows
    ratio = (b[0]/a[0])**3
    print("k^3",ratio,"contact/fm²",b[4]/.84**2)
    print("muH - scaled H",*(y-ratio*x for x,y in zip(a[1:],b[1:])))
