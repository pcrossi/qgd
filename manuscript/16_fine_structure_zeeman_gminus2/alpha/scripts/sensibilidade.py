"""Variação em ppm com os demais parâmetros fixos."""
from math import exp, pi

a = 9 / (8*pi**4) * (pi**5/1920)**0.25
b = 1 / 137.035993887  # estimativa central dos pares
for p in (1, 2, 4):
    print(p, 1e6*((b/a)**p-1))
ratio = (b/a)**4 * (1+b)/(1+a) * exp((1/a-1/b)/2)
print("Pi_G", 1e6*(ratio-1))
