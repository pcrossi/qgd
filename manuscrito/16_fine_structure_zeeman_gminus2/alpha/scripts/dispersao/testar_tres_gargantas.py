"""Teste condicional de orientação; Q em GeV, raios em fm."""
from math import exp, sqrt
import numpy as np
from testar_casca_proton import radius, evaluate, h


def moments(z, n):
    u, w = np.polynomial.legendre.leggauss(n)
    phi = 2*np.pi*np.arange(2*n)/(2*n)
    angles = 2*np.pi*np.arange(3)/3
    proj = np.sqrt(1-u[:, None, None]**2)*np.cos(phi[:, None]-angles)
    f = np.exp(1j*z*proj).mean(axis=2)
    return np.array([w @ f.mean(axis=1), w @ (abs(f)**2).mean(axis=1)])/2


if __name__ == "__main__":
    j = lambda x: np.sinc(x/np.pi)
    for q in (0, .05, .1, .2, .4):
        z = q*radius/.1973269804
        exact = [j(z), (1+2*j(sqrt(3)*z))/3]
        err = [max(abs(moments(z,n)-exact)) for n in (12, 24)]
        assert max(err)<1e-12
        print(q, exact[0]**2, exact[1], exact[1]-exact[0]**2, err)
    for m in h.MASSES[:2]:
        k, _, _, _, contact, _ = evaluate(m, 1e-12, radius)
        y = k*radius/.1973269804
        for d in (0., .1, .25, .5):
            ratios = np.sqrt([1-d, 1-d, 1+2*d])
            assert abs(np.mean(ratios**2)-1)<1e-14
            ratio = np.mean(ratios**2*np.exp(-y*ratios))
            print(m, d, contact*ratio, contact*(ratio-exp(-y)))
