"""B22: certify the regenerated interpolation pencils of class 67376 (index eight).

For each pencil K with a regenerated integer kernel basis (from regenerate-pencil.py), this script
  1. saturates the kernel lattice (all integer vectors in the rational span of the basis: with pivot columns P and
     E = B_P^{-1} B, an integer u gives the integer vector uE exactly when u lies in den * (G^T)^{-1}, G the Hermite
     basis of the columns of den*E), LLL-reduces it (python-flint fmpz_mat.lll) and orders the vectors by height;
  2. picks two vectors f, g whose gcd G over Z[X,Y] is a product of the lines X-a (0<=a<=8), Y-a and X+Y-c (c<=16),
     which are nonzero at every evaluation point (X,Y) = (j,k) with 9 <= j <= k, j + k = n large;
  3. rechecks exactly that f and g have the recorded multiplicity at every grid point (all partial derivatives of
     order below the requirement vanish there);
  4. bounds Res_X(f/G, g/G), a nonzero integer polynomial in Y because the quotients are coprime, by Hadamard on the
     Sylvester matrix over the unit circle: log2 |coefficients| <= (m/2) log2 sum_i |f_i|_1^2 + (n/2) log2 sum_i |g_i|_1^2
     where f/G = sum_i f_i(Y) X^i has X-degree n and g/G has X-degree m; Cauchy's root bound then shows that f and g
     cannot both vanish at (j,k) once k > 2^R. Since k >= n/2, the pencil is nonzero for n >= 2^(R+1).
     As an independent check, the specializations at a random Y = y0 modulo p = 2^31-1 keep their X-degrees and are
     coprime, so the resultant is nonzero.
  5. records the member height max(h(f), h(g)) in bits, which replaces the archive's recorded coefficient height.

Usage (repository root): python verification/octic-b22/certify-pencils.py REGEN_DIR OUT.json [K ...]
REGEN_DIR holds pencil-K.json from regenerate-pencil.py.
"""
import hashlib
import json
import math
import random
import sys
import time

import flint

sys.set_int_max_str_digits(0)
P = 2147483647
pencils = json.load(open("verification/octic-b22/pencils.json"))
regen, out = sys.argv[1], sys.argv[2]
ks = [int(a) for a in sys.argv[3:]] or list(range(len(pencils)))
ctx = flint.fmpz_mpoly_ctx.get(("X", "Y"), "lex")
X, Y = ctx.gens()
rng = random.Random(699)


def height(v):
    return max(abs(int(c)) for c in v).bit_length()


def saturate(basis):
    """Integer basis of (rational span of basis) intersected with Z^N."""
    r, N = len(basis), len(basis[0])
    mod = flint.nmod_mat([[c % P for c in v] for v in basis], P).rref()[0]
    piv = []
    for i in range(r):
        piv.append(next(c for c in range(N) if int(mod[i, c]) != 0))
    BP = flint.fmpz_mat([[basis[i][c] for c in piv] for i in range(r)])
    E = flint.fmpq_mat(BP).inv() * flint.fmpq_mat(flint.fmpz_mat(basis))
    den = 1
    for i in range(r):
        for c in range(N):
            q = int(E[i, c].q)
            den = den * q // math.gcd(den, q)
    T = flint.fmpz_mat([[int(E[i, c] * den) for i in range(r)] for c in range(N)]).hnf()
    G = flint.fmpz_mat([[T[i, j] for j in range(r)] for i in range(r)])
    assert all(T[i, j] == 0 for i in range(r, min(N, r + 1)) for j in range(r))
    L = (flint.fmpq_mat(G).inv() * den).transpose()
    S = L * E
    out = []
    for i in range(r):
        row = [S[i, c] for c in range(N)]
        assert all(q.q == 1 for q in row)
        out.append([int(q.p) for q in row])
    return out


def line_ok(q):
    d = q.to_dict()
    if q.total_degree() != 1:
        return None
    a = d.get((1, 0), 0)
    b = d.get((0, 1), 0)
    c = d.get((0, 0), 0)
    if (a, b) == (1, 0) and 0 <= -c <= 8:
        return f"X-{-c}"
    if (a, b) == (0, 1) and 0 <= -c <= 8:
        return f"Y-{-c}"
    if (a, b) == (1, 1) and 0 <= -c <= 16:
        return f"X+Y-{-c}"
    if (a, b) == (-1, 0) or (a, b) == (0, -1) or (a, b) == (-1, -1):
        return line_ok(-q)
    return None


def requirements(p):
    pts = [(x, t - x) for t in range(8) for x in range(t + 1)]
    if p["kind"] == "row":
        return {pt: p["requirements"][sum(pt)] for pt in pts}
    return {(x, y): m for x, y, m in p["requirements"]}


def check_multiplicities(f, req):
    top = max(req.values())
    fa = f
    for a in range(top):
        fab = fa
        for b in range(top - a):
            for (x0, y0), m in req.items():
                if a + b < m:
                    assert int(fab(x0, y0)) == 0, (a, b, x0, y0)
            fab = fab.derivative(1)
        fa = fa.derivative(0)


def resultant_bits(f, g):
    """Upper bound in bits for the coefficients of Res_X(f, g) (Hadamard on the unit circle)."""
    def rows(h):
        norms = {}
        for (i, j), c in h.to_dict().items():
            norms[int(i)] = norms.get(int(i), 0) + abs(int(c))
        return max(norms), sum(v * v for v in norms.values())
    n, sf = rows(f)
    m, sg = rows(g)
    return (m * math.log2(sf) + n * math.log2(sg)) / 2 + 1e-6, n, m


def specialized_coprime(f, g, n, m):
    for _ in range(5):
        y0 = rng.randrange(1, P)
        polys = []
        for h, deg in ((f, n), (g, m)):
            coeffs = [0] * (deg + 1)
            for (i, j), c in h.to_dict().items():
                coeffs[int(i)] = (coeffs[int(i)] + int(c) * pow(y0, int(j), P)) % P
            polys.append(flint.nmod_poly(coeffs, P))
        if polys[0].degree() == n and polys[1].degree() == m:
            return polys[0].gcd(polys[1]).degree() == 0, y0
    return False, None


results = []
try:
    results = json.load(open(out))
except (FileNotFoundError, json.JSONDecodeError):
    pass
done = {r["pencil"] for r in results}
for k in ks:
    if k in done:
        continue
    p = pencils[k]
    t0 = time.time()
    data = json.load(open(f"{regen}/pencil-{k}.json"))
    mons = [tuple(m) for m in data["monomials"]]
    basis = [[int(c) for c in v] for v in data["basis"]]
    raw = max(height(v) for v in basis)
    sat = saturate(basis)
    red = flint.fmpz_mat(sat).lll() if len(sat) > 1 else flint.fmpz_mat(sat)
    vecs = [[int(red[r, c]) for c in range(red.ncols())] for r in range(red.nrows())]
    vecs = [v for v in vecs if any(v)]
    vecs.sort(key=height)
    t_lll = time.time() - t0
    pairs = sorted(((max(height(vecs[a]), height(vecs[b])), a, b)
                    for a in range(len(vecs)) for b in range(a + 1, len(vecs))))
    chosen = None
    for h, a, b in pairs[:20]:
        f = ctx.from_dict({mons[i]: vecs[a][i] for i in range(len(mons)) if vecs[a][i]})
        g = ctx.from_dict({mons[i]: vecs[b][i] for i in range(len(mons)) if vecs[b][i]})
        G = f.gcd(g)
        lines = []
        if G.total_degree() > 0:
            content, factors = G.factor()
            lines = [(line_ok(q), e) for q, e in factors]
            if any(name is None for name, _ in lines):
                continue
        fq, fr = divmod(f, G)
        gq, gr = divmod(g, G)
        assert fr == 0 and gr == 0
        chosen = (h, a, b, f, g, lines, fq, gq)
        break
    assert chosen, f"pencil {k}: no pair with line gcd among the first 20"
    h, a, b, f, g, lines, fq, gq = chosen
    req = requirements(p)
    check_multiplicities(f, req)
    check_multiplicities(g, req)
    bits, n, m = resultant_bits(fq, gq)
    coprime, y0 = specialized_coprime(fq, gq, n, m)
    assert coprime, k
    R = math.ceil(bits) + 1
    digest = hashlib.sha256(json.dumps([[str(c) for c in vecs[a]], [str(c) for c in vecs[b]]]).encode()).hexdigest()
    rec = {"pencil": k, "column": p["column"], "degree": p["degree"], "kind": p["kind"], "nullity": len(basis),
           "raw_height_bits": raw, "saturated": True, "lll_heights": [height(v) for v in vecs], "pair": [a, b],
           "member_height_bits": h, "recorded_height_bits": p["height_bits"],
           "gcd_lines": [[name, e] for name, e in lines], "residual_x_degrees": [n, m],
           "residual_heights": [max(abs(int(c)) for c in fq.coeffs()).bit_length(),
                                max(abs(int(c)) for c in gq.coeffs()).bit_length()],
           "resultant_bits_bound": round(bits, 3), "root_bits": R, "nonzero_for_n_ge_2_power": R + 1,
           "recorded_nonzero_for_n_ge_2_power": p["nonzero_for_n_ge_2_power"],
           "modp_check": {"p": P, "y0": y0, "coprime": coprime}, "pair_sha256": digest,
           "multiplicities_checked": True, "seconds": round(time.time() - t0, 1), "lll_seconds": round(t_lll, 1)}
    print(json.dumps({x: rec[x] for x in rec if x != "lll_heights"}), flush=True)
    results.append(rec)
    results.sort(key=lambda r: r["pencil"])
    json.dump(results, open(out, "w"), indent=1)
