"""Read the vector figure sources and check their plotted values independently."""
from fractions import Fraction as Q
from math import atanh, cos, log, sin, sqrt
from pathlib import Path
import re

from exchange import TABLES


FIG = Path(__file__).resolve().parents[1] / "figures"


def cost(radius):
    p = (1+radius)/2
    return log(2)+p*log(p)+(1-p)*log(1-p)


def approach():
    text = (FIG/"approach.tex").read_text()
    curves = re.findall(r"plot coordinates \{(.*?)\};", text, re.S)
    assert len(curves) == 4
    b, x, r = 1/2, 1/4, 3/4
    for index, curve in enumerate(curves):
        a = (2/3, -2/3)[index % 2]
        gap = log(3) if a > 0 else log(5/3)
        points = re.findall(r"\(([\d.]+),([\d.]+)\)", curve)
        assert len(points) == 81
        previous = None
        for j, (xx, yy) in enumerate(points):
            t = j/80
            L = (1-cos(t*gap))/2
            # Compute distance from the three differences of means. Recover
            # cost independently from the radius polynomial in Proposition 2.7.
            dx, dy = x*(1-2*L), (b-a)*(1-2*L)
            dz = r*x*a*sin(t*gap)
            distance = sqrt(dx*dx+dy*dy+dz*dz)
            assert previous is None or distance < previous
            previous = distance
            c1 = (1 if a > 0 else -31)/24 + r*r/36
            c2 = x*x+(a-b)**2-(r*x*a)**2
            change = cost(sqrt(x*x+b*b+c1*L+c2*L*L))-cost(sqrt(x*x+b*b))
            assert not j or change*a > 0
            y = 14+34*distance if index < 2 else 42+650*change
            assert abs(float(xx)-(13 if index < 2 else 95)-60*t) < 1e-6
            assert abs(float(yy)-y) < 1e-6
    print("Figure VIII.1 · 324 coordinates, both distances and both cost signs")


def pairing():
    text = (FIG/"pairing.tex").read_text()
    rows = re.findall(r"\d+/(?:blueink|accent)/[12]/(\d+)/(\d+)/(\d+)", text)
    marks = re.findall(r"(?:blueink|accent)/([\d.]+)/([\d.]+)", text)
    # Rates are the only triples whose first value has a fractional part.
    marks = [(float(g), float(v)) for g, v in marks if "." in g]
    assert len(rows) == len(marks) == 2
    for W, (a, b, total), (gap, pct) in zip(TABLES, rows, marks):
        assert W == ((int(a), int(b), 1), (int(b), int(a), 3), (1, 3, 20))
        assert sum(W[i][i] for i in range(3)) == int(total)
        angle = atanh(int(total)/96)
        assert abs(2*angle-gap) < 1e-9
        assert round(100*sin(angle)**2, 2) == pct
    print("Figure VIII.3 · marginal tables, angular rates and endpoint percentages")


def clock():
    text = (FIG/"clock.tex").read_text()
    assert r"(q)--(z)" in text and r"(b)--(z)" in text
    assert r"(86,49) circle" in text and r"at (89,49) {$0$}" in text
    marks = re.findall(r"([\d.]+)/[\d.]+/\{(\d+/\d+)\}", text)
    assert len(marks) == 2
    # Recover the two bounds from the body moments and the reference means.
    B, L, A, D = Q(2,5), Q(3,5), Q(2,5), Q(3,20)
    residual = abs(L*A-B*D)
    for (position, label), bound in zip(marks, [residual/(2*(L+B)), residual/(2*B)]):
        assert Q(label) == bound == (Q(position)-86)/240
    print("Figure VIII.4 · clock controls and calibrated distance markers")


def run():
    approach()
    pairing()
    clock()


if __name__ == "__main__":
    run()
