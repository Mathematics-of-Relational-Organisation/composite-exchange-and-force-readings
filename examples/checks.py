"""Volume VIII · finite checks for Composite Exchange and Force Readings."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import acos,atanh,cos,sin,log,sqrt,tanh,pi

def close(a,b):
    assert abs(a-b)<1e-12,(a,b)


def forecast():
    # VIII §6.3. Compute the common interval and independently enumerate
    # the pairs satisfying the sum and difference conditions of Proposition 2.7.
    plus=(F(48,100),F(52,100))
    ab=F(1,3)
    for minus,expected in [((F(24,100),F(25,100)),(F(72,100),F(75,100))),
                           ((F(27,100),F(28,100)),None)]:
        lo=max(0,2*plus[0]/(1+ab),2*minus[0]/(1-ab))
        hi=min(1,2*plus[1]/(1+ab),2*minus[1]/(1-ab))
        assert ((lo,hi) if lo<=hi else None)==expected
        # Here p=2r/3 and m=r/3. The common grid on p and m has
        # three times the resolution of the induced grid on their sum.
        oriented=[F(n,300) for n in range(301)]
        totals=[F(n,100) for n in range(101)]
        sums={p+m for p in oriented if plus[0]<=p<=plus[1]
                   for m in oriented if minus[0]<=m<=minus[1]
                   and p+m<=1 and p-m==ab*(p+m)}
        assert sums=={r for r in totals if lo<=r<=hi}
    # Invert oriented marks on the first branch. Check the neutral
    # endpoints against the law calculated from the recovered sum.
    for t in (.125,.5,1):
        values=[]
        for n in range(72,76):
            r=n/100
            marks=[cos(t*atanh(r*(1+sign*ab)/2))**2 for sign in (1,-1)]
            recovered=sum(tanh(acos(sqrt(x))/t) for x in marks)
            close(recovered,r)
            values.append(cos(t*atanh(recovered/2))**2)
        assert all(x>y for x,y in zip(values,values[1:]))
    print('VIII Proposition 2.7 and Proposition 1.2 · compatible and disjoint intervals, neutral inversion at three extents')

from diagnostics import run as diagnostics
from diagrams import run as diagrams
from comparisons import run as paired
from exchange import run as exchange
from matter import run as scalar


if __name__ == "__main__":
    forecast()
    paired()
    exchange()
    scalar()
    diagnostics()
    diagrams()
