"""Alta energia: inverso do acoplamento pela parte real da polarização."""
from math import sqrt, log, pi
from scipy.integrate import quad
from testar_dois_pions import density, spectrum, MPI, MASSES, ALPHA, evaluate


def temporal(E, tol, tc=1., onset=1.):
    S = E*E
    poles, steps = spectrum(tc, onset)
    assert S > max(s for s, _ in poles+steps)
    opts = dict(epsabs=tol, epsrel=tol, limit=200)
    lep = 0.
    for m in MASSES:
        v = sqrt(1-4*m*m/S)
        root = 2*m*m/S/(1+v)
        def integrand(x):
            u = x*(1-x)
            return 4*u/pi*log(abs(1-S*u/(m*m)))
        a = quad(integrand, 0, .5, points=[root, min(.49,100*root)], **opts)[0]
        # Subtração analítica do polo em z=v, sem formar 1-v.
        reg = quad(lambda z: z*z+v*v-3, 0, 1, **opts)[0]
        b = (reg+v*(3-v*v)/2*log((1+v)/(2*root)))/(3*pi)
        assert abs(a-b)<2e-8, (m,a,b)
        lep += a
    s0, w = poles[0]
    width = .1474
    slope = (sqrt(w/(pi*sqrt(s0)*width*density(s0,sqrt(s0),width)))-1)/s0
    def kernel(s):
        return S/(s*(S-s))
    def band(s):
        return density(s,sqrt(s0),width)*(1+slope*s)**2*kernel(s)
    had = quad(band,4*MPI**2,steps[0][0],points=[s0],**opts)[0]
    had += sum(weight*kernel(s) for s,weight in poles[1:])
    had += sum(c*log(abs(1-S/s)) for s,c in steps)
    return 1/ALPHA-lep-had


if __name__ == "__main__":
    print("H, 2S-2P, OPAL, L3, L3, space Z, C", evaluate(1,1,"peak",1e-12)[1:])
    for E in (57.77, 193.2):
        for tc,onset in ((1,1),(2/3,1),(1,1.25)):
            a,b = [temporal(E,t,tc,onset) for t in (1e-8,1e-11)]
            print(E,tc,onset,b,abs(a-b))
            assert abs(a-b)<2e-7
    # OPAL, tabela 17, ajuste por seções de choque. Sem combinar as linhas.
    for E,x,up,down in [(188.6,127.1,3.8,3.3),(191.6,134.9,16.5,10.7),
                        (195.5,131.2,6.9,5.7),(199.5,130.3,7.2,5.8),
                        (201.6,134.1,11.5,8.5),(204.9,122.1,5.5,4.4),
                        (206.6,123.4,4.,3.4)]:
        y = temporal(E,1e-11)
        assert abs(y-temporal(E,1e-8))<2e-7
        print(E,round(y,4),round((y-x)/(up if y>x else down),3))
