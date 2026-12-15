"""Finite checks with exact probabilities and numerical amplitudes."""
from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import comb, log, pi, sin, sqrt, tan

SIGNS = (-1, 1)
ROOT2 = sqrt(2)
TAU = pi / log(3 + 2 * ROOT2)


def close(a, b, tol=2e-11):
    if abs(a - b) > tol:
        raise AssertionError((a, b))


def phase(bias, extent):
    """Coherence multiplier for the Z family, with the supported convention."""
    if abs(bias) == 1:
        return 1
    return exp(1j * extent * log((1 + bias) / (1 - bias)))


def paired_tables():
    def sign_mass(outcome, mean):
        return (1+outcome*mean)/Q(2)

    def law(m, beta, body=False):
        table = {}
        for b,l,z in product(SIGNS, repeat=3):
            table[b,l,z] = sum(sign_mass(q,m)*sign_mass(b,q*Q(1,2))*
                               sign_mass(l,q*Q(3,4))*sign_mass(z,beta*(b if body else q))
                               for q in SIGNS)
        assert sum(table.values()) == 1 and min(table.values()) >= 0
        return table

    def moments(table):
        return tuple(sum(m*w[i] for w,m in table.items()) for i in range(7))

    def expand(p):
        return {(b,l,z,b*l,b*z,b*l*z,l*z):mass for (b,l,z),mass in p.items()}

    def tv(p,q):
        return sum(abs(p[key]-q[key]) for key in p)/2

    reference = law(Q(4,5),Q(4,5))
    source = law(0,Q(4,5))
    body = law(0,Q(2,5),True)
    nearest = law(0,Q(11,25))
    B,L = moments(expand(reference))[:2]
    assert (B,L) == (Q(2,5),Q(3,5))
    first_six = (0,0,0,Q(3,8),Q(2,5),0)
    assert moments(expand(source)) == first_six+(Q(3,5),)
    assert moments(expand(body)) == first_six+(Q(3,20),)
    assert tv(source,body) == Q(9,40) and tv(nearest,body) == Q(9,100)
    for w in body:
        b,l,z = w
        assert source[w]-body[w] == 9*l*z/Q(160)
        assert nearest[w]-body[w] == 9*z*(l-b)/Q(400)
    for trial, expected in ((source,0), (nearest,0), (body,Q(9,50))):
        scores = {x:Q(0) for x in (-2,0,2)}
        for ((br,lr,_),mr),((b,l,z),mv) in product(reference.items(),trial.items()):
            scores[z*(lr*b-br*l)] += mr*mv
        assert sum(scores.values()) == 1
        assert sum(x*p for x,p in scores.items()) == expected
        values = moments(expand(trial))
        assert L*values[4]-B*values[6] == expected
    N, alpha, delta = 5000,0.05,0.01
    cutoff = delta + sqrt(8*log(2/alpha)/N)
    miss = exp(-N*(0.18-delta-cutoff)**2/8).real
    assert round(cutoff,5)==0.08683 and round(miss,4)==0.0133
    print(f"Proposition 5.9 · exact tables and paired scores, cutoff {cutoff:.7f}, miss bound {miss:.7f}")


def run():
    paired_tables()


if __name__ == "__main__":
    run()
