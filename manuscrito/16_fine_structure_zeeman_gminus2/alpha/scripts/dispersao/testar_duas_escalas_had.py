"""Polarização espacial isolada. Reutiliza os espectros sem refit."""
from unittest.mock import patch
from testar_corrente_par import displaced
import testar_dois_pions as p


def test(tc, onset, tol):
    probes = (("2 GeV", 0., 4., 0., 0.), ("Z", 0., 91.1876**2, 0., 0.))
    with patch.object(p, "DATA", probes), patch.object(p, "mode", return_value=0.):
        x = p.evaluate(tc, onset, "peak", tol)
    return x[1], x[3]*p.ALPHA, x[4]*p.ALPHA


if __name__ == "__main__":
    a = p.ALPHA
    z = 91.1876**2
    lep = lambda s: sum(p.mode(0.,s,m,False,True,1e-12) for m in p.MASSES)
    print("light", [a*(displaced(0,s,p.MASSES[0])-lep(s)) for s in (4.,z)])
    print("same leptons reference", (1-.027483)/a-lep(z))
    for tc, onset in [(2/3,1.),(1.,1.),(1.,1.25),(1.,1.5)]:
        x,y = [test(tc,onset,t) for t in (1e-8,1e-12)]
        assert max(abs(i-j) for i,j in zip(x,y))<1e-7
        h,b,c = y
        inv = (1-c)/a-lep(z)
        assert abs(inv-p.evaluate(tc,onset,"peak",1e-12)[-2])<1e-8
        print(tc,onset,h,b,c,inv,"missing",.006409-b,.027483-c)
        if tc == onset == 1:
            low = (.006409-.000063)/b, (.006409+.000063)/b
            high = (.027483-.000118)/c, (.027483+.000118)/c
            print("scale bands",low,high)
            assert low[1]<1<high[0]
