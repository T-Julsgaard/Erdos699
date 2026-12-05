"""B16/B19 shape search. Usage (from verification/octic-b16): python joint-clause-search.py SEED NSAMPLES CMAX EMULT [THETA.json] [OUT.json]
For each random shape (c<=CMAX, e<=EMULT*c) of the eight 72226 seeds, the block-adjusted joint clause of
joint-clause-gauge.py is tested at every corner; the margin is the least, over the clause primes, of its exit along
that coordinate minus the threshold theta_p. Corners with margin >= 0 are closed by one clause."""
import json, sys, random
import numpy as np
src = open('joint-clause-gauge.py').read().split("th = json.load")[0]
exec(src)
RS, NS, CMAX, EM = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
TH = sys.argv[5] if len(sys.argv) > 5 else '../../research/coordination/b11-handoff/theta.json'
th = json.load(open(TH))
th = th['corners'] if isinstance(th, dict) else th
th = [r for r in th if all(x is not None for x in r['theta'].values())]
rnd = random.Random(RS)
best = np.full(len(th), -10 ** 9); bestedge = [None] * len(th)
for P, Q in seeds():
    for _ in range(NS):
        c = rnd.randint(4, CMAX); d = rnd.randint(1, c - 1); e = rnd.randint(1, EM * c)
        try: om, Z, K = consts(P, Q, (c, d, e))
        except (ValueError, ZeroDivisionError): continue
        if not (om > 0 and Z > 0): continue
        for i, r in enumerate(th):
            v = r['corner']
            if not excluded(v, om, Z, K): continue
            tht = {int(k): x for k, x in r['theta'].items()}
            worst = 10 ** 9
            for p in K:
                k = PR.index(p); lo, hi = v[k], 10000
                if tht[p] - v[k] <= 0: continue
                z2 = list(v); z2[k] = tht[p]
                if not excluded(z2, om, Z, K):
                    while hi - lo > 2:
                        mid = (lo + hi) // 2; z2 = list(v); z2[k] = mid
                        if excluded(z2, om, Z, K): lo = mid
                        else: hi = mid
                    worst = min(worst, hi - tht[p])
            if worst > best[i]: best[i] = worst; bestedge[i] = (P, Q, c, d, e, round(om, 4), round(Z, 3))
    print(P, Q, 'corners with margin >= 0:', int((best >= 0).sum()), 'median best', int(np.median(best)), flush=True)
json.dump(dict(best=best.tolist(), edges=bestedge), open(sys.argv[6] if len(sys.argv) > 6 else f'b16s_{RS}.json', 'w'))
print('done', flush=True)
