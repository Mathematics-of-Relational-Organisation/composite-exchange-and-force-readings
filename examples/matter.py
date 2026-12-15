"""Common rates, finite profiles and the points in Figure VIII.2."""
from cmath import exp
from collections import defaultdict
from fractions import Fraction
from itertools import product, combinations
from math import atanh, comb, cos, log, log1p, pi, prod, sin, sqrt, fsum
from pathlib import Path
import re


def close(a, b, tol=2e-11):
    if abs(a-b) > tol * max(1, abs(a), abs(b)):
        raise AssertionError((a, b))


def check(condition):
    if not condition:
        raise AssertionError('matter check failed')


def spectral(X, t):
    # Work in a basis of X. Calculate the cost and slope independently.
    d = len(X)
    close(sum(X), 0)
    a = [1+t*l for l in X]
    check(min(a) > 0)
    return (fsum(w*log1p(t*l) for w,l in zip(a,X))/d,
            fsum(l*log(w) for l,w in zip(X,a))/d)


def scalar():
    for d in range(2, 13):
        X = [d-1] + [-1]*(d-1)
        for i in range(1,100):
            t = i/100
            C,G = spectral(X,t)
            h = 1e-6
            close((spectral(X,t+h)[0]-spectral(X,t-h)[0])/(2*h), G, 3e-8)
            defect = t*G-2*C
            j = i*(d-1)-100*(d-2)
            if j == 0:
                close(defect,0)
            else:
                check(j*defect > 0)
        if d > 2:
            t = (d-2)/(d-1)
            C,G = spectral(X,t)
            close(t*G, 2*C)
    for X in ([2,-1,-1], [-2,1,1], [1,0,-1], [3,-2,2,-3], [0,1,-1,0]):
        for i in range(1,100):
            eps = i/100
            t = eps/max(map(abs,X))
            C,G = spectral(X,t)
            check(abs(t*G/(2*C)-1) <= eps*(1+eps)/(6*(1-eps)**2))
    # Same core overlap, including an antisymmetric weight. Propagate
    # diagonal shell inputs as a mixture of joint state vectors. The
    # interior basis is the +1 and -1 eigenbasis of the core exchange.
    for d in (2,3,5):
        X = [d-1] + [-1]*(d-1)
        x = 0.68
        for r in (0, .5, .75, 1, -.75):
            entries = [(i,j,sg,(1+sg*r)*(1+x*X[j])/(2*d*d))
                       for i,j,sg in product(range(d),range(d),(-1,1))]
            mean = sum(w*sg for i,j,sg,w in entries if i == j)
            gap = log((1+mean)/(1-mean))
            close(d*abs(mean), abs(r))
            for t in (0,.7,4.,8.):
                A,B = [0.]*d,[0.]*d
                for i,j,sg,w in entries:
                    amps = defaultdict(complex)
                    amps[i,j] += cos(t*gap/2)
                    amps[j,i] += 1j*sg*sin(t*gap/2)
                    for (a,b),u in amps.items():
                        A[a] += w*abs(u)**2
                        B[b] += w*abs(u)**2
                for v,sign in [(A,-1),(B,1)]:
                    theta=x*(1+sign*cos(t*2*atanh(r/d)))/2
                    for l,p in zip(X,v):
                        close(p,(1+theta*l)/d)
                    close(sum(p*log(d*p) for p in v),spectral(X,theta)[0])
            if mean:
                m = pi/(2*abs(gap))
                cost = lambda t: spectral(X,x*(1+cos(t*gap))/2)[0]
                close((cost(m+1e-5)-cost(m-1e-5))/(2e-5),
                      -abs(gap)*x/2*spectral(X,x/2)[1],1e-8)
    for r in (.5,.75):
        for angle in (0, .2, 2*pi/3, pi):
            a=r*((1+2*cos(angle))/3)**2
            nu2=log((2+a)/(2-a))
            for d in (2,3,16):
                nu=log((d+a)/(d-a))
                if angle == 0 and d == 3:
                    close(nu, log(7/5) if r == .5 else log(5/3))
                if angle == 2*pi/3:
                    close(nu, 0)
                close(d*(exp(nu)-1)/(exp(nu)+1),
                      2*(exp(nu2)-1)/(exp(nu2)+1))
    print('Theorem 3.1, Theorem 3.2 and Proposition 3.3 · shell propagation, slope bound, sign and cross-clock relation')


def profiles():
    for d in (3,5,8):
        for k in range(d+1):
            X=[-1,1]*k+[0,0]*(d-k)
            for t in (0,.02,.3,.85):
                C,G=spectral(X,t)
                f,df=spectral([-1,1],t)
                close(C,k/d*f)
                close(G,k/d*atanh(t))
                close(f*G,df*C)
                if t == 0 or k == 0:
                    check(C == G == 0)
                else:
                    close(G/C, df/f)
            # A nonzero gap still leaves an empty probe at the blank.
            if k == 0:
                nu=2*atanh(.75/(2*d))
                check(nu > 0)
                for t in (0,pi/(2*nu),pi/nu):
                    theta=.4*(1+cos(nu*t))
                    check(all((1+theta*l)/(2*d) == 1/(2*d) for l in X))
    # Rebuild the monic polynomial of X by the power-sum recursion.
    for X in ([2,-1,-1],[-1,0,1],[1,-1,2,-2],[1,0,1,-1,0,-1]):
        d=len(X)
        p=[sum(x**i for x in X) for i in range(d+1)]
        e=[1]
        for j in range(1,d+1):
            e.append(sum((-1)**(i-1)*e[j-i]*Fraction(p[i],j) for i in range(1,j+1)))
        for x in range(-5,6):
            check(sum((-1)**j*e[j]*x**(d-j) for j in range(d+1))==prod(x-l for l in X))
    print('Construction 3.4 and Theorem 3.5 · exact response ratios and Newton recovery, including zeros and repeats')


def drawing():
    fig=Path(__file__).resolve().parents[1]/'figures/scalar.tex'
    plots=re.findall(r'plot coordinates \{(.*?)\};',fig.read_text(),re.S)
    check(len(plots)==4)
    for i,plot in enumerate(plots):
        pts=re.findall(r'\(([\d.]+),([\d.]+)\)',plot)
        check(len(pts)==81)
        for j,(x,y) in enumerate(pts):
            if i<2:
                close(float(x),12+59*j/80,1e-6)
                q=sin(pi*j/80)**2
                want=14+40*(q if i==0 else 1-q)
            else:
                t=j/100
                close(float(x),95+75*t,1e-6)
                C,G=spectral([i-1]+[-1]*(i-1),t)
                want=20+160*(t*G/(2*C)-1 if t else 0)
            check(abs(want-float(y))<6e-6)
    print('Figure VIII.2 · 324 coordinates')


def run():
    scalar()
    profiles()
    drawing()


if __name__ == "__main__":
    run()
