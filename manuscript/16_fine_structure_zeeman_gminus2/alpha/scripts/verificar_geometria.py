"""Controles das notas 01–04. Python 3.10+, apenas biblioteca padrão."""
from fractions import Fraction as F
from itertools import permutations, product
from math import cos, sin, pi, sqrt, prod
from cmath import exp


def check(ok):
    if not ok:
        raise ArithmeticError("Falha no controle geométrico")


def sign(p):
    return (-1)**sum(a > b for i,a in enumerate(p) for b in p[i+1:])


def chamber():
    orbit = set()
    oriented = set()
    fixed = 0
    for p in permutations(range(5)):
        for s in product((-1,1), repeat=4):
            signs = (*s, prod(s))  # W(D5): número par de inversões
            check(prod(signs) == 1)
            other = (*s, sign(p)*prod(s))
            oriented.add(tuple((i+1)*e for i,e in zip(p,other)))
            v = tuple((i+1)*e for i,e in zip(p,signs))
            orbit.add(v)
            fixed += v[0] == 1
            order = sorted(range(5), key=lambda i: -abs(v[i]))
            first = [1 if v[i]>0 else -1 for i in order[:4]]
            flip = (*first, prod(first))
            check(tuple(v[i]*e for i,e in zip(order,flip)) == (5,4,3,2,1))
    check((len(orbit),fixed) == (1920,192))
    check(len(oriented)==1920 and len(orbit & oriented)==960)
    for x in ((7,5,3,2,1),(11,10,9,8,7)):
        L = x[0]
        jac = prod(F((6-i)*x[i]**(5-i),x[i-1]**(6-i)) for i in range(1,5))
        check(2*x[4]/jac == F(L**5,60) == F((2*L)**5,len(orbit)))
    print("Órbita, estabilizador do relógio:",len(orbit),fixed)


def circuit():
    angles = [2*pi*j/5 for j in range(5)]
    def row(a):
        z = exp(1j*a)
        return [t*h/2 for t in (cos(a),sin(a)) for h in (z*z,sqrt(2)*z,1)]
    rows = list(map(row,angles))
    total = error = 0.
    for i,a in enumerate(angles):
        for j,b in enumerate(angles[:i+1]):
            m = sum(x*y.conjugate() for x,y in zip(rows[i],rows[j]))
            d = min(i-j,5-i+j)
            k = (1,(1+sqrt(5))/16,(1-sqrt(5))/16)[d]
            error = max(error,abs(m*exp(-1j*(a-b))-k))
            if i != j:
                total += abs(m)**4
    check(error < 1e-13 and abs(total-35/4096)<1e-13)
    print("Erro máximo da covariância:",error,"soma dos determinantes:",total)


if __name__ == "__main__":
    A,B = F(1,8),F(1,24)
    check(4*A == 2*A+6*B and 4*A+12*B == 1)
    chamber()
    circuit()
