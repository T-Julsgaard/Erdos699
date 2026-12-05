"""Float screen of square-centre edges for class 72226 (rows (2,1,1,0): centre {3,5} on n-1, outer 2 on n-2, 7 on n).
Same arithmetic as check-octic-67376-edges.py / general_pade.constants (seed a=b=1, P-Q=1), in double precision.
Usage: py gen72226.py validate | py gen72226.py search CMAX EMULT SAMPLES SEED OUT.json"""
import json, math, sys, random
import numpy as np
from math import lgamma, log, floor

LN2 = log(2.0); H = 1_000_000 * LN2
CENTRE = {3, 5}
PRIMES = (2, 3, 5, 7)


def factor(n):
    out = {}
    for p in PRIMES:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
    assert n == 1
    return out


def rate(c, d, e):
    s = c + e; v = np.array([e, c - d, d]); t = np.arange(1, 30 * s + 1)
    fl = (v[:, None] * t[None, :]) // s
    ok = (fl.sum(0) == t - 2) & np.all((v[:, None] * t[None, :]) % s != 0, axis=0)
    term = s / t - np.max(v[:, None] / (fl + 1), axis=0)
    return float(term[ok & (term > 0)].sum())


def lnbeta_block(a, b, c, r):
    j = np.arange(c + 1)
    lc = np.array([lgamma(c + 1) - lgamma(k + 1) - lgamma(c - k + 1) for k in j])
    lb = np.array([lgamma(b + k + 1) - lgamma(a + b + k + 2) for k in j]) + lgamma(a + 1)
    terms = lc + lb + (c - j) * log(1 - r) + j * log(r)
    m = terms.max()
    return m + log(np.exp(terms - m).sum())


def edge(P, Q, shape, gfrac=0.98):
    left, right = factor(P), factor(Q)
    c, d, e = shape
    if not (c > d > 0 and e > 0): return None
    S, h = c + e, c + e - d
    x, y, z = e, c - d, d
    if y < 1: return None
    G = floor(rate(c, d, e) * 1000) / 1000 * gfrac
    eta = 1.0 / P
    ent = S * log(S) - sum(t * log(t) for t in (x, y, z))

    def mode(a, b, r):
        K = a * (1 + r) + z + b * r
        m = (K - math.sqrt(K * K - 4 * r * S * a)) / (2 * r * S)
        if not 0 < m < 1: return None
        return a * log(m) + z * log(1 - m) + b * log(1 - r * m)

    lq = mode(y, x, 1 - eta); le = mode(x, y, eta)
    if lq is None or le is None: return None
    lead = 0.5 * log(S / (x * y * z)) + 1 / (12 * S) - log(2 * math.pi)
    KB = max(log(y if s == 0 else x * z / S) + lead + lnbeta_block(y + s - 1, z - s, x - s, 1 - eta) - lq - s * log(P) for s in (0, 1))
    KE = max(log(y if s == 0 else x * z / S) + lead + lnbeta_block(x - s, z - s, y + s - 1, eta) - le + (s - 1) * log(P) for s in (0, 1))
    omega = (h - e) * log(P) - ent - lq + G
    Z = c * log(Q) + (h - y) * log(P) - ent - le + G
    if not (omega > 0 and Z > 0): return None
    M0 = max(2000, int((log(20000) + KB) / omega) + 1)
    if not 2 * H > (M0 + 1) * Z * 1.0000001: return None
    lnkappa = -log(4) - KE
    tg = {}
    for p, k in (left | right).items():
        kp = (h if p in left else c) * k * log(p)
        tau = 1 - 2 * kp / Z
        loss = kp * (1 - lnkappa / Z)
        if p not in CENTRE and not tau > 0: return None
        aa = floor((tau - (max(loss, 0) + LN2) / H) * 10000) - 1
        if (p not in CENTRE and aa <= 0) or (10000 + aa) // 2 - 1 <= 0: return None
        tg[p] = (10000 + aa) // 2 - 1 if p in CENTRE else aa
    return dict(P=P, Q=Q, shape=[c, d, e], M0=M0, G=G, targets=tg)


def seeds():
    """P - Q = 1 with one side {3,5}-smooth and the other {2,7}-smooth, up to 10^9."""
    def smooth(ps, lim):
        out = {1}
        for p in ps:
            out = {v * p ** k for v in out for k in range(60) if v * p ** k <= lim}
        return out
    A, B = smooth((3, 5), 10 ** 9), smooth((2, 7), 10 ** 9)
    res = []
    for a in A:
        for P, Q in ((a, a - 1), (a + 1, a)):
            if Q >= 1 and ((P in A and Q in B) or (P in B and Q in A)) and P > 1 and Q > 1:
                res.append((P, Q))
    return sorted(set(res))


if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        E = json.load(open(sys.argv[2]))['edges']
        bad = 0
        for ed in E[:60]:
            r = edge(ed['P'], ed['Q'], tuple(ed['shape']))
            same = r is not None and r['M0'] == ed['M0'] and {str(k): v for k, v in r['targets'].items()} == ed['targets']
            if not same:
                bad += 1; print('MISMATCH', ed, r)
        print('validated', 60 - bad, 'of 60;', 'seeds', seeds())
    else:
        CMAX, EMULT, NS, RS, OUT = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        corners = np.array(json.load(open(sys.argv[7]))['results'][0]['bad'])
        rnd = random.Random(RS); found = []; best = np.full(len(corners), -10 ** 9)
        for P, Q in seeds():
            keys = sorted(factor(P) | factor(Q))
            idx = [PRIMES.index(p) for p in keys]
            for _ in range(NS):
                c = rnd.randint(4, CMAX); d = rnd.randint(1, c - 1); e = rnd.randint(1, EMULT * c)
                r = edge(P, Q, (c, d, e))
                if not r: continue
                t = np.array([r['targets'][p] for p in keys])
                m = (t[None, :] - corners[:, idx]).min(1)
                if (m > best).any() or (m > 0).any():
                    best = np.maximum(best, m)
                    if (m > 0).any(): found.append(dict(r, positive=int((m > 0).sum())))
            print(P, Q, 'best margin min', int(best.min()), 'max', int(best.max()), 'positive corners', int((best > 0).sum()), flush=True)
        json.dump(dict(edges=found, best=best.tolist()), open(OUT, 'w'))
