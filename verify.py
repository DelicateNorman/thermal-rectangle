"""Exact certificates for minimax ambiguity in the two-layer slab."""

from fractions import Fraction as F
from itertools import product

known = list(product([F(3, 100), F(13, 40)], [F(1, 40), F(14, 25)]))
wide = list(product([F(1, 25), F(3, 2)], [F(1, 6), F(2, 5)]))
ratio = F(28532918492744589, 23610064404747761)


def lower(t, A):
    h = 4 * A - 1
    return h * t * t / 2 + (1 - h) * max(F(0), t - F(1, 2)) ** 2


def physical(world, A):
    p, S, m, B = world
    assert 0 < m < 1 and p > 0 and S > 0 and lower(m, A) < B < A * m


def response(world, A, setting):
    p, S, m, B = world
    x, y = setting
    return p * ((x + S * A) * (y + S * m) / (x + y + S) - S * B)


def limits(world, A, setting, e):
    return tuple(
        response(world, A, tuple(t * (1 + i * e) for t in setting)) for i in [-1, 1]
    )


def pair(H, L, A, at, e):
    h, k = limits(H, A, at, e)
    low, r = limits(L, A, at, e)
    return h - r, low - k


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def solve(M, target):
    n = len(M)
    a = [[F(v) for v in row] + [F(t)] for row, t in zip(M, target, strict=True)]
    for i in range(n):
        k = next(k for k in range(i, n) if a[k][i])
        a[k], a[i] = a[i], a[k]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(n):
            if j != i:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    out = [row[-1] for row in a]
    assert [dot(m, out) for m in M] == list(target)
    return out


def row(at, sign):
    x, y = at
    A = F(13, 20)
    e = F(2, 25)
    X, Y = x * (1 - sign * e), y * (1 - sign * e)
    U, V = x * (1 + sign * e), y * (1 + sign * e)
    h = (X + A) / (1 + X + Y)
    low = (U + A) / (1 + U + V)
    return [sign * h * Y, sign * h, -sign * low, -sign], sign * low * V


def profiles(v):
    r, u, t, D = v
    C = F(17, 50)
    H = (r, 1, u / r, (C + D) / r)
    L = (1, 1, t, C)
    for h in H, L:
        physical(h, F(13, 20))
    return H, L


def known_certificate():
    A = F(13, 20)
    e = F(2, 25)
    M, b = zip(*(row(at, s) for at, s in zip(known, [-1, 1, 1, 1])))
    v = solve(M, b)
    dual = solve(list(zip(*M)), [1, 0, 0, 0])
    assert min(dual) > 1 and dot(dual, b) == v[0] == ratio
    H, L = profiles(v)
    ys = []
    for i, z in enumerate(known):
        gaps = pair(H, L, A, z, e)
        assert gaps[i == 0] == 0 and gaps[i != 0] < 0
        a = limits(H, A, z, e)
        ys.append(a[i == 0])
    assert len(set(ys)) == 4
    print("ratio", ratio, "dual weights", list(map(float, dual)))
    print("common readings", list(map(float, ys)))
    for i in range(4):
        g = [F(64) if j == i else -F(1) for j in range(4)]
        step = solve(M, g)
        assert step[0] > 0
        inc = [a + h / 10**8 for a, h in zip(v, step)]
        U, V = profiles(inc)
        for j, z in enumerate(known):
            val = max(pair(U, V, A, z, e))
            if j == i:
                assert val > 0
            else:
                assert val < 0
    print("all four omissions allow strict increases")
    return H, L, M, b, dual


def wide_certificate():
    A = F(1, 2)
    e = F(1, 25)
    H = (F(5, 4), 1, F(4, 5), F(9, 25))
    L = (1, 2, F(83, 100), F(48, 125))
    for v in H, L:
        physical(v, A)
    slopes = [g for z in wide for g in pair(H, L, A, z, e)]
    assert max(slopes) < -F(1, 2000)
    y, u = wide[0][1], wide[1][1]
    hi, lo = u * (1 + e) - y * (1 - e), u * (1 - e) - y * (1 + e)
    assert lo > 0 and hi / lo == F(96, 79) < H[0] / L[0]
    print(
        "eight strict inequalities; least slack",
        -max(slopes),
        "two-setting upper",
        hi / lo,
    )
    return H, L


def test(M, b, dual, H, L):
    assert len(M) == len(dual) == 4 and min(dual) > 0
    assert [dot(c, dual) for c in zip(*M)] == [1, 0, 0, 0]
    assert dot(b, dual) == ratio
    for u in (H, L):
        physical(u, F(1, 2))
    for z in wide:
        assert max(pair(H, L, F(1, 2), z, F(1, 25))) < 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    _, _, M, b, dual = known_certificate()
    H, L = wide_certificate()
    test(M, b, dual, H, L)
    bad = [
        (M[:-1], b, dual, H, L),
        (M, b, [dual[0] + 1, *dual[1:]], H, L),
        (M, b, dual, H, (1, 2, L[2], F(0))),
        (M, b, dual, H, (1, 1, L[2], L[3])),
    ]
    for row0 in bad:
        try:
            test(*row0)
        except AssertionError:
            continue
        raise ArithmeticError("mutation")
    print(
        "rejected missing row, altered weight, infeasible source and wrong internal scale"
    )
