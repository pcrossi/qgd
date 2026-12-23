"""Controle 1S e 2P-2S da casca de 17.8. Unidades meV e fm."""
from math import exp
from scipy.integrate import quad
from testar_h_muonico import evaluate, h

radius = (1+h.ALPHA/4)*.011591040463*1.5*386.159268/8


def shell(y, n, tol):
    def kernel(x):
        t = x*y
        shape = exp(-2*t) if n == 1 else exp(-t)*(1-t+t*t/6)
        return 6*x*(1-x)*shape
    return quad(kernel, 0, 1, epsabs=tol, epsrel=tol)[0]


if __name__ == "__main__":
    for label, m in zip(("H", "muH"), h.MASSES):
        for r in (.84, radius):
            k, _, _, band, contact, dip = evaluate(m, 1e-12, r)
            y = k*r/.1973269804
            s1, s2 = [shell(y, n, 1e-12) for n in (1, 2)]
            assert abs(s2-exp(-y)) < 1e-14
            assert max(abs(shell(y,n,1e-8)-s) for n,s in enumerate((s1,s2),1)) < 1e-13
            shift = contact*s2
            print(label,r,"1S",-8*contact*s1,"2P-2S",contact,shift,dip,
                  "shell-dip",shift-dip,"HVP",band,"Zemach",4*r/3)
