"""Collect irreducible curves through the quartic low-label points with their
multiplicity vectors, from the maximal vectors of degree <= dmax."""
import random, sys, pickle
import sympy as sp
from quartic_nef import PTS, cond_rows, kernel_Q, monos

n, j = sp.symbols("n j")


def mult_at(F, p, q):
    G = sp.Poly(sp.expand(F.subs({n: n + p, j: j + q}, simultaneous=True)), n, j)
    return min(a + b for (a, b) in G.monoms())


def mults(F):
    return tuple(mult_at(F, p, q) for (p, q) in PTS)


def main(dmax):
    random.seed(1)
    found = {}
    for d in range(1, dmax + 1):
        for line in open(f"maxvec_d{d}.txt"):
            m = list(map(int, line.split()))
            if sum(m) == 0:
                continue
            rows, N = cond_rows(d, m)
            ker = kernel_Q(rows, N)
            if not ker:
                continue
            coeffs = [sum(random.randint(-9, 9) * v[i] for v in ker) for i in range(N)]
            F = sum(c * n ** a * j ** b for c, (a, b) in zip(coeffs, monos(d)))
            F = sp.Poly(sp.together(F) * sp.denom(sp.together(F)), n, j)
            for fac, _ in sp.factor_list(F.as_expr())[1]:
                fac = sp.Poly(fac, n, j)
                if fac.total_degree() == 0:
                    continue
                key = sp.Poly(fac.as_expr() / fac.LC(), n, j).as_expr()
                mv = mults(fac.as_expr())
                if sum(mv) == 0:
                    continue
                k = (fac.total_degree(), mv)
                if k not in found:
                    found[k] = sp.expand(key)
    with open("curves.pkl", "wb") as f:
        pickle.dump({k: str(v) for k, v in found.items()}, f)
    print(len(found), "irreducible curve types")
    for (dg, mv), F in sorted(found.items()):
        if dg >= 2:
            print(dg, mv, F)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
