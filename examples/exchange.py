"""Checks for the matched composite exchange. Python 3.10+, standard library.

Represent the full 54 by 54 bipartite space by sparse weighted kets.
Measure the exchange probabilities and propagate the two spectral branches
before forming the reduced shell density. No frequency is fitted to a curve.
"""
from cmath import exp
from collections import defaultdict
from itertools import permutations, product
from math import acos, atanh, cos, log, pi, sin, sqrt, tanh

# Construction 4.4. Rows label the first core, columns the second.
TABLES = (((2, 8, 1), (8, 2, 3), (1, 3, 20)),
          ((8, 2, 1), (2, 8, 3), (1, 3, 20)))
F = {p: (-1)**sum(i > j for n, i in enumerate(p) for j in p[n+1:])/sqrt(6)
     for p in permutations(range(3))}
H = {(i, i, i): 1/sqrt(3) for i in range(3)}
T = {k: abs(x) for k, x in F.items()}
PATTERNS = (F, H, T)


def check(x, y, label, tol=2e-12):
    if not abs(x-y) < tol:
        raise AssertionError((label, x, y))


def rotate(v, t):
    # A plane rotation about the third axis on the first ternary site.
    result = defaultdict(float)
    c, s = cos(t), sin(t)
    for (i, j, k), x in v.items():
        for a, y in enumerate(((c, s, 0), (-s, c, 0), (0, 0, 1))[i]):
            if y:
                result[a, j, k] += x*y
    return result


def pair(left, right, p=1):
    return {(i, j): a*b*sqrt(p) for i, a in left.items() for j, b in right.items()}


def prepare(W, angle=0):
    return [pair(PATTERNS[i], rotate(PATTERNS[j], angle), W[i][j]/48)
            for i, j in product(range(3), repeat=2)]


def binary(x, y):
    # Spectral kets scaled by square roots of their probabilities.
    length = sqrt(x*x+y*y)
    for sign in (-1, 1):
        p = sqrt((1+sign*length)/4)
        yield p, sign*p*((x+1j*y)/length if length else 1)


def shell(a, b, x):
    return [[u*v for u in first for v in second]
            for first, second in product(binary(0, a), binary(x, b))]


def joint(cores, shells):
    return [{(i, j, k): z*y for (i, j), z in core.items() for k, y in enumerate(sh)}
            for core, sh in product(cores, shells)]


def whole(idx):
    i, j, k = idx
    return j, i, (0, 2, 1, 3)[k]


def one_site(idx):
    i, j, k = idx
    return (j[0], *i[1:]), (i[0], *j[1:]), k


def act(states, t, swap=whole):
    parts = []
    plus = minus = 0.
    for ket in states:
        row = {}
        for k in ket.keys() | {swap(i) for i in ket}:
            x, y = ket.get(k, 0), ket.get(swap(k), 0)
            u, w = (x+y)/2, (x-y)/2
            row[k] = u, w
            plus += abs(u)**2
            minus += abs(w)**2
        parts.append(row)
    check(plus+minus, 1, "state trace")
    if min(plus, minus) < 1e-14:
        return states, 0.
    l, r = exp(1j*t*log(plus)), exp(1j*t*log(minus))
    out = [{k: l*u+r*w for k, (u, w) in row.items()} for row in parts]
    return out, log(plus)-log(minus)


def reduced_kets(states):
    for ket in states:
        rows = defaultdict(lambda: [0j]*4)
        for (i, j, k), value in ket.items():
            rows[i, j][k] = value
        yield from rows.values()


def density(kets):
    m = [[0j]*4 for _ in range(4)]
    for ket in kets:
        for i, u in enumerate(ket):
            for j, v in enumerate(ket):
                m[i][j] += u*v.conjugate()
    return m


def readings(m, index=1):
    low = (0, 2) if index == 1 else (0, 1)
    d = 1 if index == 1 else 2
    off = sum(m[i][i+d] for i in low)
    return 2*off.real, -2*off.imag, 2*sum(m[i][i].real for i in low)-1


def survival(states):
    total = 0.
    for ket in states:
        projected = defaultdict(complex)
        for (i, j, k), z in ket.items():
            projected[j, k] += F.get(i, 0)*z
        total += sum(abs(z)**2 for z in projected.values())
    return total


def exchange_covariance(states):
    # V swaps i,j. Y_A Z_B flips the high bit of k and contributes i(-1)^(A+B).
    v = yz = both = 0j
    for ket in states:
        for (i, j, k), amplitude in ket.items():
            phase = 1j*(-1)**(k//2+k%2)
            v += ket.get((j, i, k), 0).conjugate()*amplitude
            yz += ket.get((i, j, k ^ 2), 0).conjugate()*phase*amplitude
            both += ket.get((j, i, k ^ 2), 0).conjugate()*phase*amplitude
    return both-v*yz


def test_single_fold():
    # The two disjoint supports have the same weights in both preparations.
    fh, hf = pair(F, H, .75), pair(H, F, .25)
    gap = 2*atanh(sqrt(3)/4)
    for cores, expected_gap, left in (([fh, hf], 0, .75), ([{**fh, **hf}], gap, .25)):
        initial = joint(cores, shell(0, 0, .5))
        out, actual_gap = act(initial, pi/gap)
        check(actual_gap, expected_gap, "one-fold gap")
        check(survival(initial), .75, "initial left fold")
        check(survival(out), left, "final left fold")
        right = [{(j, i, k): z for (i, j, k), z in ket.items()} for ket in out]
        check(survival(right), 1-left, "final right fold")


def test_mark(W, r):
    signed = []
    for i, (a, b) in enumerate(((2/3, .5), (-2/3, .5), (0, .5))):
        x = .25
        sh = shell(a, b, x)
        sigma = density(sh)
        out, gap = act(joint(prepare(W), sh), 1)
        m = density(reduced_kets(out))
        check(survival(out), 11/48, "fold at first core")
        check(gap, 2*atanh(r*(1+a*b)/2), "exchange gap")
        u, w = cos(gap/2), sin(gap/2)
        for j, k in product(range(4), repeat=2):
            p, q = (0, 2, 1, 3)[j], (0, 2, 1, 3)[k]
            check(m[j][k], u*u*sigma[j][k]+w*w*sigma[p][q]
                  +1j*r*u*w*(sigma[p][k]-sigma[j][q]), "Theorem 1.1")
        X, Y, Z = readings(m)
        inferred = 2*tanh(acos(sqrt(X/x)))
        check(inferred, 2*tanh(gap/2), "inversion")
        check(inferred/(1+a*b), r, "orientation correction in §6.2")
        if r == .75 and a == 2/3:
            check(inferred, 1, "uncorrected oriented mark")
        check(X, x*u*u, "mark")
        check(Y, b+(a-b)*w*w, "orientation")
        check(Z, r*x*a*u*w, "transverse")
        D2 = sum((h-k)**2 for h, k in zip(readings(m, 0), readings(m)))
        check(D2, (x*x+(a-b)**2)*cos(gap)**2+(r*x*a*sin(gap))**2, "Theorem 2.2")
        if a and a*(X*X+Y*Y+Z*Z-x*x-b*b) <= 0:
            raise AssertionError("local cost did not change in the predicted direction")
        if i < 2:
            signed.append(tanh(acos(sqrt(X/x))))
        else:
            splus, sminus = signed
            check(splus+sminus, r, "Proposition 2.7 recovered agreement")
            check(splus-sminus, r/3, "Proposition 2.7 relative orientation")
            check(gap, 2*atanh((splus+sminus)/2), "held-out neutral gap")
            check(inferred, r, "Proposition 1.2")
            print(f"Construction 4.4 · r={r} · neutral rate {gap:.9f} · transferred {1-X/x:.2%}")


def test_clock(W, r):
    def y(angle):
        _, gap = act(joint(prepare(W, angle), shell(0, 0, .5)), .7)
        q = r*((1+2*cos(angle))/3)**2
        check(gap, 2*atanh(q/2), "Proposition 6.1 rotated input")
        return gap**2
    omega = 2*atanh(r/2)
    fp, fpp = 8*omega/(4-r*r), (32+16*r*omega)/(4-r*r)**2
    A, B = 2*r*fp/3, r*fp/6+2*r*r*fpp/9
    y0 = y(0.)
    for h in (.16, .08, .04):
        y1, y2 = y(h), y(2*h)
        check((y0-y1)/h**2, A, "quadratic response", 1.01*B*h*h)
        check((y2-4*y1+3*y0)/(12*h**4), B, "quartic residual", 4*B*h*h)


def test_pattern_records():
    # Work in the orthonormal F,H,T basis. One register reflection per pair.
    labels = list(product(range(3), repeat=2))
    ready = [1/3]*9
    pointers = {}
    for k, label in enumerate(labels):
        normal = [v - (j == k) for j, v in enumerate(ready)]
        scale = 2*sum(v*n for v, n in zip(ready, normal))/sum(n*n for n in normal)
        out = [v-scale*n for v, n in zip(ready, normal)]
        mean = sum(v*w for v, w in zip(ready, out))
        check(log((1+mean)/(1-mean)), log(2), "recorder gap")
        for j, v in enumerate(out):
            check(v, int(j == k), "ordered label recorded")
        pointers[label] = out

    # Compute the mutual information from the joint law independently of cost.
    for W in TABLES:
        weights = [W[i][j]/48 for i, j in labels]
        law = [[p*abs(v)**2 for v in pointers[label]] for p, label in zip(weights, labels)]
        record = list(map(sum, zip(*law)))
        for p, q in zip(weights, record):
            check(q, p, "register distribution")
        info = sum(p*log(p/(w*q)) for w, row in zip(weights, law)
                   for q, p in zip(record, row) if p)
        cost = sum(q*log(9*q) for q in record)
        check(cost+info, log(9), "register cost and mutual information")

    # Two symmetric pure states have identical core margins and shell laws.
    amp = 1/sqrt(2)
    equal = {(0, 0): amp, (1, 1): amp}
    unequal = {(0, 1): amp, (1, 0): amp}
    sh = shell(0, 0, .5)
    matrices = []
    for psi, two_folds, expected_gap in ((equal, .5, log(3)), (unequal, 0, 0)):
        check(abs(psi.get((0, 0), 0))**2, two_folds, "two folds")
        for i, j in product(range(2), repeat=2):
            left = sum(psi.get((i, k), 0)*psi.get((j, k), 0) for k in range(2))
            right = sum(psi.get((k, i), 0)*psi.get((k, j), 0) for k in range(2))
            check(left, .5*(i == j), "first core marginal")
            check(right, .5*(i == j), "second core marginal")
        out, gap = act(joint([psi], sh), 1)
        check(gap, log(3), "coherent neutral gap")
        matrices.append(density(reduced_kets(out)))
        # Each register outcome supplies one unnormalised ket after tracing E.
        reduced = [{ij: a*pointers[ij][k] for ij, a in psi.items()} for k in range(9)]
        for i, j in product(psi, repeat=2):
            check(sum(v[i]*v[j].conjugate() for v in reduced), .5*(i == j),
                  "maximally mixed on the two recorded alternatives")
        _, recorded_gap = act(joint(reduced, sh), 1)
        check(recorded_gap, expected_gap, "gap after recording")
    for i, j in product(range(4), repeat=2):
        check(matrices[0][i][j], matrices[1][i][j], "two-pattern shell law")
    print("Sections 4.2 and 4.4 · ordered records, coherent margins and fold counts")


def test_inverse():
    # Equal spectrum, both margins and all shell trajectories. Only a test
    # sensitive to the core distinguishes the double-fold probabilities.
    v = ((2, 7, 1), (8, 1, 2), (1, 2, 24))
    w = ((1, 7, 2), (8, 2, 1), (2, 1, 24))
    if sorted(sum(v, ())) != sorted(sum(w, ())):
        raise AssertionError("inverse example spectrum")
    for W in (v, w):
        if tuple(map(sum, W)) != (10, 11, 27) or tuple(map(sum, zip(*W))) != (11, 10, 27):
            raise AssertionError("inverse example margins")
        check(sum(W[i][i] for i in range(3)), 27, "fixed diagonal")
    for a, b in ((0, .5), (2/3, -.5), (-2/3, -.5)):
        matrices = []
        for W in (v, w):
            out, _ = act(joint(prepare(W), shell(a, b, .25)), 1.2)
            matrices.append(density(reduced_kets(out)))
            projected = 0.
            for ket in out:
                coeff = [0j]*4
                for (i, j, k), z in ket.items():
                    coeff[k] += F.get(i, 0)*F.get(j, 0)*z
                projected += sum(abs(z)**2 for z in coeff)
            check(projected, W[0][0]/48, "Theorem 4.3 double-fold probability")
        for i, j in product(range(4), repeat=2):
            check(matrices[0][i][j], matrices[1][i][j], "same shell density")


def run():
    if sorted(sum(TABLES[0], ())) != sorted(sum(TABLES[1], ())):
        raise AssertionError("forward example spectrum")
    for W, r in zip(TABLES, (.5, .75)):
        for margin in (W, zip(*W)):
            for row, target in zip(margin, (11, 13, 24)):
                check(sum(row), target, "marginal counts")
        test_mark(W, r)
        test_clock(W, r)
    test_pattern_records()
    test_inverse()
    test_single_fold()

    # Theorem 4.3. Same count and diagonal agreement, different coherence.
    FH, HF = pair(F, H, .5), pair(H, F, .5)
    for core, expected in (([FH, HF], 0), ([{**FH, **HF}], log(3))):
        _, gap = act(joint(core, shell(0, 0, .5)), 1)
        check(gap, expected, "coherence comparison")
    # Proposition 1.3. Two diagonal core patterns with weights 3/4 equal and 1/4 unequal.
    # A one-letter encoding suffices because the whole exchange permutes them.
    cores = [{(0, 0): sqrt(.75)}, {(0, 1): .5}]
    initial = joint(cores, shell(0, 0, .5))
    t = pi/(2*log(11/5))
    first, gap = act(initial, t)
    kept, _ = act(first, t)
    fresh_input = joint(cores, list(reduced_kets(first)))
    check(exchange_covariance(first), 7/64, "old pair at replacement")
    check(exchange_covariance(fresh_input), 0, "independent pair at replacement")
    fresh, gap2 = act(fresh_input, t)
    check(gap, gap2, "same second gap")
    check(readings(density(reduced_kets(kept)))[0], 0, "retained pair")
    check(readings(density(reduced_kets(fresh)))[0], .5*7/32, "replacement")
    print("Theorem 1.1, Proposition 1.2, Proposition 1.3, Theorem 2.2, Proposition 2.7, Theorem 4.3, Construction 4.4 and Proposition 6.1 · finite checks passed")


if __name__ == "__main__":
    run()
