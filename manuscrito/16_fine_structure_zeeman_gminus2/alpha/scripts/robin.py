"""Apêndice H: calibração inversa com os valores publicados na seção 7."""
from decimal import Decimal as D, localcontext


def sweep(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        a, b = D("137.035993887"), D("137.035999177")
        target = (b / a) ** 4
        rows = []
        for percent in (0, 10, 25, 50, 75, 90, 100):
            f = D(percent) / 100
            t = (1 - f) / 3
            lo, hi = D(0), target - 1
            for _ in range(4 * precision):
                r = (lo + hi) / 2
                if (1 + f*r) * (1 + t*r)**3 < target:
                    lo = r
                else:
                    hi = r
            assert abs(a * ((1 + f*r)*(1 + t*r)**3).sqrt().sqrt() - b) < D("1e-25")
            rows.append((percent, f*r*10**9, t*r*10**9, r*10**9))
        assert min(rows, key=lambda row: row[-1])[0] == 25
        assert abs(rows[2][-1] - 4*(b/a-1)*10**9) < D("1e-20")
        return rows


if __name__ == "__main__":
    print("f (%) | elongação | cada torção | total (ppb)")
    for low, high in zip(sweep(36), sweep(60)):
        assert abs(low[-1] - high[-1]) < D("1e-20")
        p, e, t, r = high
        print(f"{p:3} | {e:.3f} | {t:.3f} | {r:.6f}")
