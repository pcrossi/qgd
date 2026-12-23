"""H e muônio: diferenças de frequência em kHz; fontes sem spin na leitura."""
from unittest.mock import patch
import testar_dispersao_hidrogenio as h
import testar_dois_pions as pi


def shifts(mass, radius, tol):
    me = h.MASSES[0]
    k = h.ALPHA * me * mass / (me + mass)
    with patch.object(h, "K", k), patch.object(pi, "K", k):
        light = [h.atom(m, tol) for m in h.MASSES]
        old = [10/9 * sum(x) / 1000 for x in zip(*light)]
        band = pi.evaluate(1, 1, "peak", tol)[1:3]
    size = 2/3 * h.ALPHA * k**3 * (radius/0.1973269804)**2 / h.H / 1000
    return k, *old, *band, size, size/8


if __name__ == "__main__":
    results = {}
    for name, m, r in (("H0", h.MP, 0), ("H", h.MP, .84), ("Mu", h.MASSES[1], 0)):
        x, y = [shifts(m, r, t) for t in (1e-8, 1e-12)]
        err = max(abs(i/j-1) for i,j in zip(x,y) if j)
        assert err < 1e-7
        results[name] = y
        print(name, *(f"{v:.9g}" for v in y), "err", err)
    a, b = results["H"], results["Mu"]
    assert a[:5] == results["H0"][:5]
    ratio = (a[0]/b[0])**3
    print("k^3 ratio", ratio)
    for i in (1,3,5):
        print("H - scaled Mu (kHz)", *(a[j]-ratio*b[j] for j in (i,i+1)))
