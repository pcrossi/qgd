"""Controle racional do fator dos pares e dos polinômios condicionados."""
from fractions import Fraction as F
from math import comb


def condicionado(a, b, x):
    return sum((-1)**(j+k)*comb(a, j)*comb(b, k)*comb(j+k, j)*(1+j+k)
               * x**j * (1-x)**k for j in range(a+1) for k in range(b+1))


def verificar():
    # Termos ímpares em sqrt(5) cancelam entre lados e diagonais.
    fator = F(10 * sum(comb(4, 2*j)*5**j for j in range(3)), 16**4)
    if fator != F(35, 4096):
        raise ArithmeticError(fator)
    for i in range(17):
        x = F(i, 16)
        t = 2*x-1
        p = (3*t*t-1)/2
        if (condicionado(2, 0, x), condicionado(0, 2, x),
                condicionado(1, 1, x)) != ((p-t)/2, (p+t)/2, -p):
            raise ArithmeticError(x)
    print("Fator dos dez pares:", fator)
    print("Coeficiente por par na soma simetrizada:", fator/10)
    print("Polinômios condicionados: 17 pontos racionais verificados.")


if __name__ == "__main__":
    verificar()
