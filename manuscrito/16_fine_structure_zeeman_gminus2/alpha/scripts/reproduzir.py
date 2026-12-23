"""Reprodução sem valores de referência externos."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from scipy.stats import qmc
from volume import integrate,tail
from correlacoes import expansion,weights,analytic,remainder
from verificar_geometria import chamber,circuit
from verificar_pares import verificar


def report(name,base,delta):
    c=(base+delta.mean())**.25
    err=delta.std(ddof=1)/np.sqrt(len(delta))/(4*c**3)
    print(f"{name}: ΔV={delta.mean():.12g} C={c:.12f} EP={err:.3g} inverso={8*np.pi**4/(9*c):.9f}")


def pair(P,r):
    return ((P.sum(1)**2-(P*P).sum(1))/20)@r/len(P)


def run():
    chamber()
    circuit()
    verificar()
    N=40
    print("Cauda da série:",float(tail(N)))
    for nodes,power in [(48,2),(80,3),(112,3)]:
        a=integrate(N,nodes,power)
        assert abs(a[0]-1/16)<1e-12 and a.min()>=0
        ref=a.sum()
        print("Gauss",nodes,power,"V:",*(f"{a[:j+1].sum():.14f}" for j in (10,20,30,40)))
    print(f"Independente: C={ref**.25:.12f} inverso={8*np.pi**4/(9*ref**.25):.9f}")
    n=8
    groups=expansion(n)
    blocks=[{(m,q):c for (m,q),c in groups.items()
             if sum(t!=(0,0) for t in q)==k} for k in range(2,6)]
    assert sum(map(len,blocks))==len(groups)
    base=np.array([analytic(b,n) for b in blocks])
    v0=base[0,0]
    base[:,0]=0
    scale=5*sum(((1+np.array([1,-1])*np.sqrt(5))/16)**4)
    for power in (13,16):
        rows=[]
        degrees=[]
        for i in range(12):
            p=qmc.Sobol(7,seed=81000+i).random_base2(power)
            r=remainder(p)
            x=p[:,:5]
            t=2*x-1
            even=base[0,4]+scale*1.5*pair((3*t*t-1)/2,r)
            odd=scale*.5*pair(t,r)
            V=base+np.array([weights(b,x,n)@r/len(r) for b in blocks])
            degrees.append(V[0,2::2])
            assert np.isclose(V[0,2], 2*5*sum(((1+np.array([1,-1])*np.sqrt(5))/16)**2)*pair(t,r), atol=1e-15, rtol=0)
            rows.append([v0+r.mean()-ref,even,even+odd,V[0].sum(),V[:,:7].sum(),V.sum(),V[0,4]])
        print("Sobol",power)
        by_degree=np.array(degrees)
        assert np.allclose(by_degree.sum(1),np.array(rows)[:,3],rtol=0,atol=1e-15)
        for j,delta in enumerate(by_degree.T,1):
            factor=5*sum(((1+np.array([1,-1])*np.sqrt(5))/16)**(2*j))
            print(f"B{j}={delta.mean()/factor:.10g} ΔV={delta.mean():.12g} EP(ΔV)={delta.std(ddof=1)/np.sqrt(len(delta)):.4g}")
        for name,delta in zip(("Controle independente","Paridade par","Grau quatro dos pares",
                               "Pares até 8","Todos até 6","Todos até 8","Grau quatro sem simetrizar o estimador"),
                              np.array(rows).T):
            report(name,ref,delta)


if __name__=='__main__':
    run()
