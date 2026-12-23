"""Apêndices D–G. Matrizes modais são dados da redução, não da integração principal."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import json
import numpy as np
from scipy.special import ndtri
from scipy.stats import qmc
from fractions import Fraction as F
from math import comb
from correlacoes import integral, remainder


def load(n):
    data=json.loads(Path(__file__).with_name(f"modal_{n}.json").read_text())
    L=np.array(data["L"])
    S=np.zeros((78,78))
    i,j=np.triu_indices(78)
    S[i,j]=S[j,i]=data["M"]
    k=np.zeros((12,12),int)
    i,j=np.triu_indices(12)
    k[i,j]=k[j,i]=np.arange(78)
    M=S[np.ix_(k.ravel(),k.ravel())]
    e,U=np.linalg.eigh(M)
    keep=abs(e)>1e-10
    w=e[keep]/4
    B=U[:,keep].T.reshape(-1,12,12)
    nu=w@(np.trace(B,axis1=1,axis2=2)**2+np.einsum('kij,kji->k',B,B))/(12*13)
    def grad(z):
        v=np.einsum('kij,bj->bki',B,z)
        return np.einsum('bk,bki->bi',np.einsum('bki,bi->bk',v,z.conj()).real*w,v)-nu*z
    assert np.max(abs(L@L.transpose(0,2,1)-np.eye(4)))<1e-10
    return L,nu,grad


def symmetry(grad):
    rng=np.random.default_rng(999)
    J=np.kron([[0,1],[-1,0]],np.eye(12))
    def points(n):
        x=rng.normal(size=(n,24))
        x/=np.linalg.norm(x,axis=1)[:,None]
        g=grad(x[:,:12]+1j*x[:,12:])
        return x,np.c_[g.real,g.imag]
    x,g=points(800)
    i,j=np.triu_indices(24,1)
    _,s,V=np.linalg.svd(g[:,i]*x[:,j]-g[:,j]*x[:,i],full_matrices=False)
    K=V[s<1e-10]
    R=np.zeros((len(K),24,24))
    R[:,i,j]=K
    R=R-R.transpose(0,2,1)
    u,t,_=np.linalg.svd((R@J-J@R).reshape(len(K),-1),full_matrices=False)
    H=(u[:,t<1e-9].T@R.reshape(len(K),-1)).reshape(-1,24,24)
    comm=(H[:,None]@H-H@H[:,None]).reshape(len(H),-1)
    center=len(H)-np.linalg.matrix_rank(comm,tol=1e-8)
    x,g=points(400)
    residual=np.max(abs(np.einsum('bi,kij,bj->bk',g,R,x)))
    print("E: orthogonal, canonical, center, residual",len(R),len(H),center,residual)
    assert residual<1e-10 and (len(K),len(H),center)==(19,11,2)


def window(L,nu,grad,nsteps):
    a=2*np.pi/5
    h=.1*a/(1+.1*nu)/nsteps
    x=ndtri(qmc.Sobol(24,seed=58000,bits=52).random_base2(11))
    z=(x[:,:12]+1j*x[:,12:])/np.linalg.norm(x,axis=1)[:,None]
    def f(z):
        return -1j*grad(z)
    # Uma volta completa da portadora.
    y=z.copy()
    for _ in range(5*nsteps):
        k=f(y)
        l=f(y+h*k/2)
        m=f(y+h*l/2)
        y=y+h*(k+2*l+2*m+f(y+h*m))/6
    phase=np.angle((z.conj()*y).sum(1))
    print("F: steps, median, aligned, norm error",5*nsteps,
          np.median(np.linalg.norm(y-z,axis=1)),
          np.median(np.linalg.norm(y-z*np.exp(1j*phase[:,None]),axis=1)),
          max(abs(np.linalg.norm(y,axis=1)-1)))
    return y


def marginal():
    exact=sum(comb(5,k)*2**k*(-1)**(5-k)*integral((1,)*k+(0,)*(5-k)) for k in range(6))
    for power in (13,16):
        rows=[]
        for i in range(12):
            p=qmc.Sobol(7,seed=75100+i).random_base2(power)
            g=np.prod(2*abs(2*p[:,:5]-1)-1,axis=1)
            rows.append(float(exact)+g@remainder(p)/len(g))
        print("G: power, slope, SE",power,np.mean(rows),np.std(rows,ddof=1)/np.sqrt(len(rows)))


if __name__=="__main__":
    for c in (F(1,2),F(1),F(2)):
        print("D: c, pairing per side, ratio", c,c*(3/c)*F(4,12),c**4)
    for n in (4,5):
        L,nu,grad=load(n)
        print("grid",n,"nu",nu)
        symmetry(grad)
        y=window(L,nu,grad,2)
        fine=window(L,nu,grad,4)
        print("F: max discrepancy",max(np.linalg.norm(y-fine,axis=1)))
    marginal()
