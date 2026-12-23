"""Canal de par: traço vetorial de par e projeções do tripé. Classes 2, 3 e 6."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from testar_resposta_dispersiva_opal import ALPHA, CE, DATA, response


def spin(n):
    # (+---), energia de cada partícula = 1. Média de L_zz/8 no repouso do par.
    zero = np.zeros((2, 2))
    g0 = np.diag([1., 1., -1., -1.])
    gx, gz = [np.block([[zero, p], [-p, zero]]) for p in
              (np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.]))]
    x, w = leggauss(n)
    worst = 0.
    for v in (0.001, 0.2, 0.7, 0.99, 1.):
        mass = np.sqrt(1-v*v)*np.eye(4)
        avg = 0.
        for z, weight in zip(x, w):
            p = v*(z*gz + np.sqrt(1-z*z)*gx)
            a, b = g0-p+mass, g0+p-mass
            for g in (g0, gx, gz):
                assert abs(np.trace(a@g0@b@g)) < 1e-13
            avg += weight*np.trace(a@gz@b@gz)/16
        worst = max(worst, abs(avg-(1-v*v/3)))
    assert worst < 1e-13
    return worst


def tripod(theta):
    angle = theta + 2*np.pi*np.arange(3)/3
    t = np.array([np.cos(angle), np.sin(angle)])
    u = np.ones(3)/np.sqrt(3)
    p = t.T@np.linalg.solve(t@t.T, t)
    np.testing.assert_allclose(p, np.eye(3)-np.outer(u,u), atol=1e-14)
    # Fecho linearizado, amplitudes com direções fixas: núcleo comum.
    assert np.linalg.norm(t@(np.eye(3)-p)) < 1e-13
    # Minimização independente para as três excitações e a fonte comum.
    loads = np.column_stack((np.eye(3), u))
    y = np.linalg.lstsq(t.T, loads, rcond=None)[0]
    retained = np.sum((loads-t.T@y)**2, axis=0)
    np.testing.assert_allclose(retained, [1/3, 1/3, 1/3, 1], atol=1e-13, rtol=0)
    return p, u


if __name__ == "__main__":
    for n in (4, 16, 64):
        print("Dirac", n, spin(n))
        ps = [tripod(theta)[0] for theta in np.arange(n)*2*np.pi/n]
        assert np.max(np.abs(np.array(ps)-ps[0])) < 1e-13
    p, u = tripod(0.)
    for label, tc in (("comum", u@p@u), ("relativo", np.trace(p)/3),
                      ("fecho", np.trace(np.eye(3)-p)/3),
                      ("libre", 1.)):
        values = [response(lo, hi, tc=tc)*(ALPHA*1e5 if name == "OPAL" else 1)
                  for name, lo, hi, *_ in DATA]
        r = response(0, 91.1876**2, tc=tc)
        print(label, *(f"{x:.8f}" for x in
                       (tc, *values, 1/ALPHA-r, CE/(1-ALPHA*r))))
