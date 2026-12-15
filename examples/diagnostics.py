"""Independent finite checks for the written arguments in Volume VIII."""
from cmath import exp
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import atanh, cos, factorial, isclose, log, pi, prod, sin, sqrt


def close(x, y):
    assert abs(x - y) < 1e-11, (x, y)


def curvature():
    # Swap orbits of Pauli words, with joint signs under conjugation and swap.
    dimensions = Counter()
    for i in range(4):
        for j in range(i, 4):
            parity = (-1) ** ((i == 2) + (j == 2))
            dimensions[parity, 1] += 1
            if i != j:
                dimensions[parity, -1] += 1
    assert [dimensions[pair] for pair in product((1, -1), repeat=2)] == [7, 3, 3, 3]
    for n in range(2, 16):
        tangent = [Q(n-1, n)] + [-Q(1, n)] * (n-1)
        norm = sum(map(abs, tangent))
        rho = [abs(x)/norm for x in tangent]
        assert sum(rho) == 1 and min(rho) > 0
        assert sum(n*x*x for x in tangent) == n-1
        assert sum(x*x/p for x, p in zip(tangent, rho)) == 4*Q(n-1, n)**2
    # Unequal eigenvalues and an off-diagonal tangent give strict inequality.
    for k in range(1, 10):
        p, q = k/20, 1-k/20
        assert (log(q)-log(p))/(q-p) > 2/(p+q)
    print("Propositions 2.5 and 2.6 · four sectors, blank, minimiser and strict pairs")


def derivatives():
    for k in (1, 2, 3, 5, 11):
        for t in (0.05, 0.25, 0.5, 0.85):
            a, b = 1+k*t, 1-t
            third = (-k**3/a**2 + k/b**2)/(k+1)
            close(third, k*(2*k*t-(k-1))/(a*b)**2)
            # Integrate by composite Simpson quadrature, independently of the
            # integration by parts used in Theorem 3.2.
            n = 4096
            def integrand(v):
                value = (-k**3/(1+k*v*t)**2 + k/(1-v*t)**2)/(k+1)
                return v*(1-v)*value
            total = sum((4 if j % 2 else 2)*integrand(j/n) for j in range(1, n))
            defect = (t*k*log(a/b) - 2*(a*log(a)+k*b*log(b)))/(k+1)
            assert isclose(defect, t**3*total/(3*n), abs_tol=1e-10)
    print("Theorem 3.2 and Proposition 3.3 · integrated third derivative and rational form")


def type_classes():
    # Multiplicities for all ternary count vectors through length 10.
    for k in range(1, 11):
        types = [(i, j, k-i-j) for i in range(k+1) for j in range(k-i+1)]
        for counts in types:
            p = [Q(c, k) for c in counts]
            def mass(ns):
                return factorial(k)*prod(x**n/factorial(n) for x, n in zip(p, ns))
            mode = mass(counts)
            assert mode == max(map(mass, types)) and mode >= Q(1, (k+1)**3)
    print("Proposition 4.2 · modal probability and type bound, including zero counts")


def admission(P):
    # Theorem 5.7 uses the two undivided branches, including a branch of zero mass.
    rows = []
    for sign in (-1, 1):
        branch = [(b, l, p) for (b, l, z), p in P.items() if z == sign]
        rows.append((sum(p for b, l, p in branch), sum(p*b for b, l, p in branch),
                     sum(p*l for b, l, p in branch), sum(p*b*l for b, l, p in branch)))
    J = sum(row[3] for row in rows)
    if abs(J) >= 1 or any(j != J*d for d, _, _, j in rows):
        return False
    if not J:
        return all(b == 0 for _, b, _, _ in rows)
    x = next((J*l/b for _, b, l, _ in rows if b), Q(1))
    return J**2 < x <= 1 and all(x*b == J*l and l*l <= x*d*d for d, b, l, _ in rows)


def ready_qubits():
    # Evaluate the three generators in the computational basis on |+>.
    a = b = 1/sqrt(2)
    for q in (-1, 1):
        frame = ((b+q*a)/sqrt(2), (a-q*b)/sqrt(2))
        close(a*frame[0]+b*frame[1], 1/sqrt(2))
        close(frame[0], (1+q)/2)
        close(frame[1], (1-q)/2)
        for k in (pi/6, pi/2, 2*pi/3):
            clock = (b*exp(-1j*q*k/2), a*exp(1j*q*k/2))
            close(a*clock[0]+b*clock[1], cos(k/2))
            close(2*(clock[0].conjugate()*clock[1]).imag, q*sin(k))

        # Check the two zero gains and the half-gain setting of Proposition 5.2.
        g = pi/6
        c, d = a*exp(-1j*q*g/2), b*exp(1j*q*g/2)
        for angle, gain in ((0, 0), (pi/2, .5), (pi, 0)):
            e = c*cos(angle/2)+1j*d*sin(angle/2)
            f = d*cos(angle/2)+1j*c*sin(angle/2)
            close(2*abs(f)**2-1, q*gain)
            close(2*(e.conjugate()*f).imag, q*sin(g)*cos(angle))
    print("Chapter 5 · frame and clock preparation, position and Y readings at zero and half gain")


def clocks():
    for a, q in product((0.1, 0.75, 1.9, 3.0), (-1, 1)):
        for z in (-1, 1):
            # On |+>, the Y term contributes -i z / sqrt(2) at Z outcome z.
            close((cos(a/2)-1j*z*q*sin(a/2))/sqrt(2), exp(-1j*z*q*a/2)/sqrt(2))
    signs = (-1, 1)
    def law(m, s, t, alpha, beta, body=False):
        P = {}
        for b, l, z in product(signs, repeat=3):
            P[b, l, z] = sum((1+q*m)*(1+b*q*s)*(1+l*q*t)*
                              (1+z*(alpha+beta*(b if body else q)))*Q(1, 16)
                              for q in signs)
            assert sum((1+q*m)*(1+b*q*s)*(1+l*q*t) for q in signs) == 2*(1+m*b*s+m*l*t+b*l*s*t)
        assert sum(P.values()) == 1 and min(P.values()) >= 0
        return P

    # Proposition 5.2. Enumerate the source cells in order 00, 01, 10, 11.
    half = Q(1, 2)
    sectors = (1, -1, -1, 1)

    def source(weights):
        assert sum(weights) == 1
        bias = sum(p*q for p, q in zip(weights, sectors))
        cost = log(4) + sum(p*log(p) for p in weights if p)
        return cost, law(bias, half, half, 0, 0)

    pure, first = source((1, 0, 0, 0))
    mixed, second = source((half, 0, 0, half))
    close(pure, log(4))
    close(mixed, log(2))
    assert first == second

    # With the independent Y clock at v=0, compare the two individual signs.
    replies = {}
    for m in (-1, -half, 0, half, 1):
        weights = tuple(Q(1, 4)*(1+m*q) for q in sectors)
        replies[m] = source(weights)
        _, P = replies[m]
        assert admission(P)
        for z in signs:
            branch = [(b, l, P[b, l, z]) for b, l in product(signs, repeat=2)]
            mass = sum(p for b, l, p in branch)
            assert mass == half
            assert sum(b*p for b, l, p in branch) == sum(l*p for b, l, p in branch) == m*half*mass
            assert sum(p for b, l, p in branch if b != l) == Q(3, 8)*mass
    close(replies[half][0], replies[-half][0])
    assert replies[half][1] != replies[-half][1]

    kappa = Q(2, 5)
    for m, s, t in product((-1, 0, Q(1, 3), 1), (-Q(2, 3), 0, Q(1, 2)), (Q(3, 4), 1)):
        for alpha, beta in ((1, 0), (0, 1), (Q(1, 3), -Q(2, 3)), (0, 0)):
            assert admission(law(m, s, t, alpha, beta))
        body = law(m, s, t, 0, kappa, True)
        assert not admission(body)
        J = s*t
        assert sum(z*(b*l-J)*p for (b,l,z),p in body.items()) == kappa*m*t*(1-s*s)
        if m == 0:
            sign = 1 if J >= 0 else -1
            last = 1
            for n in (2, 10, 100, 10000):
                fit = law(0, sign*Q(n-1,n), abs(J) or Q(1,n), 0, sign*kappa)
                distance = sum(abs(body[w]-fit[w]) for w in fit)/2
                assert admission(fit) and 0 < distance < last
                last = distance
            assert last < Q(1,10000)
    S = Q(3, 4)
    assert Q(1, 2)*Q(1, 4)*(1-S*S)/(2*(2+S*S)) == Q(7, 656)
    print("Chapter 5 · phase, source costs, conditional means and signs, admission, exclusion and limiting fits")


def alignment():
    r = 3/4
    assert Q(11**2 + 13**2 + 24**2, 48**2) == Q(433, 1152)
    omega = 2*atanh(r/2)
    close(omega, log(11/5))
    assert round(100*(omega/log(5/3)-1), 1) == 54.3
    first, second = 8*omega/(4-r*r), (32+16*r*omega)/(4-r*r)**2
    assert round(2*r*first/3, 5) == 0.91748
    assert round(r*first/6+2*r*r*second/9, 5) == 0.66797
    print("Chapters 4 and 6 · independent margins, rate increase and alignment coefficients")


def run():
    curvature()
    derivatives()
    type_classes()
    ready_qubits()
    clocks()
    alignment()


if __name__ == "__main__":
    run()
