"""Sensibilidade da redução de par: Q espacial em GeV, sem ajuste da dispersão."""
from testar_corrente_par import displaced, MASSES


def main():
    a, b = 137.035993887, 137.035999177  # quarto grau e Robin calibrado
    print("Q | P | inverso A | inverso B | falha produto ppb | mudança de P")
    for q in (0., .001, 1., 10., 91.1876):
        p = displaced(0., q*q, MASSES[0]) if q else 0.
        p2 = displaced(0., q*q, 0.) if q else 0.
        add = b-p
        prod = (b/a)*(a-p)
        diff = (b-a)*p/a
        assert abs(add-prod-diff) < 1e-13
        assert abs((add-(a-p))-(b-a)) < 1e-13
        print(f"{q:g} | {p:.9f} | {a-p:.9f} | {add:.9f} | "
              f"{1e9*diff/add:.6f} | {p2-p:.9f}")


if __name__ == "__main__":
    main()
