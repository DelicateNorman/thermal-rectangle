"""Solve the thermal-resistance network at each test point without the response formula."""

import sympy as s
from verify import known, wide, known_certificate, wide_certificate, limits

R = s.Rational


def network(point, conduct, depth):
    a, b = point
    S, lam = conduct
    m = depth
    # t=0 is on the right. Each node has a unit source in turn.
    knots = sorted(set([R(0), m, R(1, 2), R(1)]))
    n = len(knots)
    M = s.zeros(n)
    weight = s.zeros(n, 1)
    M[0, 0] += 1 / b
    M[-1, -1] += 1 / a
    for i, t in enumerate(knots[:-1]):
        h = knots[i + 1] - t
        G = 1 / (S * h)
        M[i, i] += G
        M[i + 1, i + 1] += G
        M[i + 1, i] -= G
        M[i, i + 1] -= G
        length = 2 * h * (lam if t < R(1, 2) else 1 - lam)
        weight[i] += length / 2
        weight[i + 1] += length / 2
    loads = M.inv()
    q = weight.T * loads
    return s.Matrix([[q[0], q[knots.index(m)], q[-1]]])


def distribution(lam, m, B):
    t = s.Symbol("t")

    # Direct thickness integral of the response deficit.
    def f(x):
        c = min(R(1, 2), x)
        return 2 * lam * s.integrate(x - t, (t, 0, c)) + 2 * (1 - lam) * s.integrate(
            x - t, (t, c, x)
        )

    W = s.Matrix([[1, 1, 1], [0, m, 1], [0, f(m), f(1)]])
    loads = W.inv() * s.Matrix([1, m, B])
    assert all(a > 0 for a in loads) and sum(loads) == 1
    return loads


def check(lam, e, settings, worlds):
    A = R(1, 4) + lam / 2
    count = 0
    for data in worlds:
        p, S, m, B = map(R, data)
        amps = distribution(lam, m, B)
        print("source fractions", list(map(float, amps)))
        for xy in settings:
            for j, h in enumerate([-1, 1]):
                point = [R(t) * (1 + h * e) for t in xy]
                y = (network(point, (S, lam), m) * amps)[0] * p
                target = R(limits(data, A, xy, e)[j])
                assert y == target
                count += 1
    print(count, "exact network endpoint temperatures match")


if __name__ == "__main__":
    check(R(4, 5), R(2, 25), known, known_certificate()[:2])
    check(R(1, 2), R(1, 25), wide, wide_certificate())
