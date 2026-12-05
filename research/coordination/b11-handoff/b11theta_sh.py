import json, sys
SHARD, NSH = int(sys.argv[2]), int(sys.argv[3])
sys.argv = ['b11lp.py', sys.argv[1]]
exec(open('b11lp.py').read().split('# sanity')[0])
out = []
for n, v in enumerate(bad):
    if n % NSH != SHARD: continue
    th = {}
    for k in range(4):
        w = list(v); w[k] = 9999
        if gap(w)[0] <= 1e-7: th[PR[k]] = None; continue
        lo, hi = v[k], 9999
        while hi - lo > 4:
            mid = (lo + hi) // 2; w = list(v); w[k] = mid
            if gap(w)[0] > 1e-7: hi = mid
            else: lo = mid
        th[PR[k]] = hi
    out.append(dict(corner=v, theta=th))
    if n % 20 == 0: print(n, v, th, flush=True)
json.dump(out, open(f'b11_theta_{SHARD}.json', 'w'))
print('done', flush=True)
