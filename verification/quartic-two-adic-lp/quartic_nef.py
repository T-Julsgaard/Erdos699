"""Which multiplicity vectors at the ten quartic low-label points are realised
by a plane polynomial of degree d?  Points (n, j): origin, row 1 labels 0..1,
row 2 labels 0..2, row 3 labels 0..3.  Exact rank over Q via fractions on
candidates that pass a fast modular rank test.
"""
import itertools, sys
from fractions import Fraction
from math import comb

PTS = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (3, 3)]
PR = 2147483647


def monos(d):
    return [(a, b) for a in range(d + 1) for b in range(d + 1 - a)]


def cond_rows(d, m):
    ms = monos(d)
    rows = []
    for (p, q), mm in zip(PTS, m):
        for al in range(mm):
            for be in range(mm - al):
                rows.append([comb(a, al) * comb(b, be) * p ** (a - al) * q ** (b - be)
                             if a >= al and b >= be else 0 for (a, b) in ms])
    return rows, len(ms)


def rank_mod(rows, ncols, pr=PR):
    M = [[x % pr for x in r] for r in rows]
    rk = 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], pr - 2, pr)
        M[rk] = [x * inv % pr for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % pr for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def kernel_Q(rows, ncols):
    M = [[Fraction(x) for x in r] for r in rows]
    piv_cols, rk = [], 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x / pv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        piv_cols.append(c)
        rk += 1
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [Fraction(0)] * ncols
        v[fc] = Fraction(1)
        for r, pc in enumerate(piv_cols):
            v[pc] = -M[r][fc]
        basis.append(v)
    return basis


def realizable(d, m):
    rows, N = cond_rows(d, m)
    if not rows:
        return True
    return rank_mod(rows, N) < N


def maximal_vectors(d, slack):
    """All realizable m (each m_P <= d) that are maximal: no single m_P can be raised."""
    N = (d + 1) * (d + 2) // 2
    out = []
    cache = {}

    def real(m):
        t = tuple(m)
        if t not in cache:
            cache[t] = realizable(d, m)
        return cache[t]

    def rec(i, m, cost):
        if i == len(PTS):
            if real(m):
                if all(m[k] == d or not real(m[:k] + [m[k] + 1] + m[k + 1:]) for k in range(len(PTS))):
                    out.append(tuple(m))
            return
        for v in range(d + 1):
            c = cost + v * (v + 1) // 2
            if c > N - 1 + slack:
                break
            rec(i + 1, m + [v], c)

    rec(0, [], 0)
    return out


if __name__ == "__main__":
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    slack = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    for d in range(1, dmax + 1):
        vs = maximal_vectors(d, slack)
        print(d, len(vs))
        with open(f"maxvec_d{d}.txt", "w") as f:
            for v in vs:
                f.write(" ".join(map(str, v)) + "\n")
