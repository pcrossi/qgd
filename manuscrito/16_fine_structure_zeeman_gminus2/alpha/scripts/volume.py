"""Deterministic integration of the series in note 05."""
from itertools import product
from collections import Counter
import numpy as np
from fractions import Fraction as Fr
from scipy.special import roots_legendre
from scipy.fft import dct


def gauss(n):
    x,w=roots_legendre(n)
    return (1+x)/2,w/2


def disk(N):
    # Exact for the angular and radial degrees of (1-d)^N.
    p,w=gauss(N//2+1)
    theta=2*np.pi*np.arange(2*N+1)/(2*N+1)
    a,b=np.sqrt(p[:,None])*np.array([np.cos(theta),np.sin(theta)])[:,None,:]
    vals=[]
    for r in np.cos(np.pi*(np.arange(N+1)+.5)/(N+1)):
        t=r*a+np.sqrt(1-r*r)*b
        z=1-((1+4*a)**2+(1+4*t)**2)/50
        vals.append([w@(z**n).mean(axis=1) for n in range(N+1)])
    out=dct(np.array(vals),type=2,axis=0)/(N+1)
    out[0]*=.5
    return np.triu(out)


def weights(N):
    pairs=Counter()
    for signs in product((-1,1),repeat=5):
        seq=sorted(range(5),key=lambda i: signs[i]*(5-i))
        for i,j in zip(seq,seq[2:]+seq[:2]):
            pairs[min(i,j),max(i,j),-signs[i]*signs[j]]+=1
    # Partial fractions in two independent sums of logarithmic gaps.
    coeff={}
    for omit in range(5):
        p=np.arange(5,0,-1)
        count=p-(np.arange(5)<=omit)
        q=p+count
        h=count*np.arange(5)/4
        for (i,j,sign),freq in pairs.items():
            for l in range(i+1):
                for k in range(i+1,j+1):
                    c=np.zeros(N+1)
                    c[0]=120*freq/(160*5)
                    for m in range(5):
                        pivot=l if m<=i else k if m<=j else None
                        if m==pivot:
                            continue
                        den=q[m]-(q[pivot] if pivot is not None else 0)
                        num=h[m]-(h[pivot] if pivot is not None else 0)
                        c=np.convolve(c,(num/den)**np.arange(N+1)/den)[:N+1]
                    key=(sign,q[l],q[k],h[l],h[k])
                    coeff[key]=coeff.get(key,0)+c
    return coeff


def tail(N):
    # Exact upper bound by the tail with d=0, all terms nonnegative.
    out=Fr(0)
    for i in range(5):
        a=[Fr(1)]+[Fr(0)]*N
        total=Fr(1)
        for j in range(5):
            p=5-j
            k=p-int(i>=j)
            q=Fr(p,p+k)
            h=Fr(k*j,4*(p+k))
            total*=q/(1-h)
            a[0]*=q
            for n in range(1,N+1):
                a[n]=q*a[n]+h*a[n-1]
        out+=(total-sum(a))/5
    return out


def integrate(N,nodes,power):
    u,w=gauss(nodes)
    x=u**power
    log=-np.log(x)
    w=w*power/u
    coeff=weights(N)
    result=np.zeros(N+1)
    for sign in (-1,1):
        phase=np.pi*x[:,None]*(1+sign*x[None,:])
        moments=(np.cos(phase.reshape(-1,1)*np.arange(N+1))@disk(N)).T.reshape(N+1,nodes,nodes)
        density=np.zeros_like(moments)
        for (sg,q1,q2,h1,h2),c in coeff.items():
            if sg!=sign:
                continue
            term=np.outer(w*x**q1,w*x**q2)
            z=h1*log[:,None]+h2*log[None,:]
            # Convolve rational series with the exponential Taylor coefficients.
            for l in range(N+1):
                density[l:]+=c[:N+1-l,None,None]*term
                term=term*z/(l+1)
        result+=np.einsum("ijk,ijk->i",moments,density)
    return result
