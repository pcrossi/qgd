"""Integrais dos blocos de Laguerre das notas 05 e 06."""
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from itertools import permutations,product
from math import comb,pi
from fractions import Fraction as F
import numpy as np

def expansion(n):
    a=2*np.pi*np.arange(5)/5
    c=np.cos(a[:,None]-a[None,:])
    H=c*(1+c)/2-np.eye(5)
    assert np.linalg.norm(H,2)<1
    # E prod Laguerre = 1/det(I+H diag(t))
    zero=(0,)*5
    minors={}
    for m in range(2,6):
        for q in combinations(range(5),m):
            minors[tuple(int(j in q) for j in range(5))]=np.linalg.det(H[np.ix_(q,q)]).real
    coef={zero:1.}
    for m in range(2,n+1):
        for q in combinations_with_replacement(range(5),m):
            k=tuple(q.count(i) for i in range(5))
            v=-sum(c*coef.get(tuple(x-y for x,y in zip(k,p)),0.) for p,c in minors.items())
            if abs(v)>1e-15:
                coef[k]=v
    pairs={}
    for k,x in coef.items():
        for l,y in coef.items():
            m=sum(k)+sum(l)
            if 0<m<=n:
                q=(m,tuple(sorted(zip(k,l))))
                pairs[q]=pairs.get(q,0)+x*y
    return pairs


def weights(pairs,x,n):
    # A leitura é permutável; agrupar os coeficientes de monômios equivalentes.
    polys={}
    for a,b in set(t for m,q in pairs for t in q):
        polys[a,b]=sum((-1)**(i+j)*comb(a,i)*comb(b,j)*comb(i+j,i)*(1+i+j)*
                       x**i*(1-x)**j for i in range(a+1) for j in range(b+1))
    w=np.zeros((n+1,len(x)))
    for (m,q),c in pairs.items():
        v=np.ones(len(x))
        for j,t in enumerate(q):
            v*=polys[t][:,j]
        if m==2:
            # Média exata das dez escolhas de par para o termo dominante.
            z=2*x-1
            v=(z.sum(axis=1)**2-(z*z).sum(axis=1))/20
        w[m]+=c*v
    return w



@lru_cache(None)
def even(a,b):
    # E[L_a(sx)L_b(s(1-x)) | x=(1±y)/2], s ~ Gamma(2,1).
    out={}
    for i in range(a+1):
        for j in range(b+1):
            c=F((-1)**(i+j)*comb(a,i)*comb(b,j)*comb(i+j,i)*(1+i+j),2**(i+j))
            for k in range(i+1):
                for l in range(j+1):
                    if (k+l)%2==0:
                        out[k+l]=out.get(k+l,F(0))+c*comb(i,k)*comb(j,l)*(-1)**l
    return [(k,c) for k,c in out.items() if c]


@lru_cache(None)
def integral(powers):
    # F_j uniformes independentes na medida de referência.
    val=F(0)
    orders=set(permutations(powers))
    for ex in orders:
        for omitted in range(5):
            t=F(1)
            for j in range(5):
                p=5-j
                t/=1+F(p-int(omitted>=j),5)+F(sum(ex[j:]),p)
            val+=t
    return val/(5*len(orders))


def analytic(pairs,n):
    w=np.zeros(n+1)
    w[0]=integral((0,)*5)
    for (m,q),c in pairs.items():
        for factors in product(*(even(a,b) for a,b in q)):
            powers,coeff=zip(*factors)
            w[m]+=c*float(integral(tuple(sorted(powers)))*np.prod(coeff))
    return w


def remainder(p):
    x=p[:,:5]
    y=np.sort(abs(2*x-1),axis=1)[:,::-1]
    l=np.log(y)
    m=(l.cumsum(1)+l*np.arange(3,-2,-1))/4
    s=l-m
    k=s.sum(1,keepdims=True)-s
    t=m+.2*s
    base=np.exp(t.sum(1,keepdims=True)-t)
    phi=np.pi*p[:,6]/2
    A=4*np.sqrt(p[:,5]/2)*np.cos(phi)
    B=8*p[:,5]*np.sin(phi)**2
    x=np.sort(x,axis=1)
    r=np.cos(2*pi*(np.roll(x,-2,axis=1)-x))
    z=np.zeros(len(y))
    direct=np.zeros_like(z)
    linear=np.zeros_like(z)
    for edge in r.T:
        for sign in (-1,1):
            d=((1+sign*A*np.sqrt(1+edge))**2+B*(1-edge))/25
            v=k*(d[:,None]-.2)
            z+=np.mean(base*(np.expm1(v)-v),axis=1)/10
            direct+=np.exp(m.sum(1,keepdims=True)-m+k*d[:,None]).mean(1)/10
            linear+=np.mean(base*v,axis=1)/10
    assert z.min()>=-1e-14
    assert np.max(abs(direct-
                      (z+linear+base.mean(1))))<1e-12
    return z
