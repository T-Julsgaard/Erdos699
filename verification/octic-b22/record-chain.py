"""B22: dependency chain of the index-eight record frontier in Chhoda's archive.

Starting from weighted89_eight_squarecenter_certified_frontier.json (the record frontier, whose rows (0,2,1,1) give the
948 corners used at 67376 and 20826), follow every `dependencies` / `dependency_sha256` map recursively, check each
listed SHA-256 against the archive file, and summarise each file: its status flags, threshold, counts of edges or
frontier corners, and any field that marks part of it as exploratory or not independently audited.
Usage: python verification/octic-b22/record-chain.py W14_DIR OUT.json
"""
import hashlib
import json
import sys
from pathlib import Path

sys.set_int_max_str_digits(0)

W = Path(sys.argv[1])
ROOT = "weighted89_eight_squarecenter_certified_frontier.json"
FLAGS = ("status", "threshold_bits", "analytic_tail_lower_bits", "edge_count", "primary_exact_frontier",
         "analytic_extension_not_independently_audited", "exploratory", "scope", "claim", "conclusion")


def deps_of(d):
    out = {}
    if isinstance(d, dict):
        for key in ("dependencies", "dependency_sha256", "inputs", "input_sha256", "source_sha256"):
            v = d.get(key)
            if isinstance(v, dict):
                out.update({f: h for f, h in v.items() if isinstance(h, str) and len(h) == 64})
    return out


nodes, todo, missing, mismatch = {}, [ROOT], [], []
while todo:
    f = todo.pop()
    if f in nodes:
        continue
    p = W / f
    if not p.exists():
        missing.append(f)
        nodes[f] = {"missing": True}
        continue
    raw = p.read_bytes()
    try:
        d = json.loads(raw)
    except ValueError:
        nodes[f] = {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "json": False, "deps": {}}
        continue
    deps = deps_of(d)
    info = {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "deps": deps}
    if isinstance(d, dict):
        for k in FLAGS:
            if k in d and len(json.dumps(d[k])) < 400:
                info[k] = d[k]
        for k in ("edges", "frontier", "records", "by_rows", "corners"):
            if isinstance(d.get(k), list):
                info[f"n_{k}"] = len(d[k])
        info["keys"] = sorted(d)[:40]
    nodes[f] = info
    for g, h in deps.items():
        gp = W / g
        if gp.exists() and hashlib.sha256(gp.read_bytes()).hexdigest() != h:
            mismatch.append((f, g))
        todo.append(g)
# content premises of the chain's edge certificates
import collections
premises, sources, other = collections.Counter(), collections.Counter(), collections.Counter()
edges_total = 0
for f, n in nodes.items():
    if n.get("missing") or not f.endswith(".json"):
        continue
    d = json.loads((W / f).read_text())
    if not isinstance(d, dict) or not isinstance(d.get("edges"), list):
        continue
    for e in d["edges"]:
        if not isinstance(e, dict):
            continue
        edges_total += 1
        if "shape" in e and "G" in e:
            premises[(f, tuple(e["shape"]), str(e["G"]), e.get("content_M0", e.get("M0")), e.get("content_source"))] += 1
            sources[e.get("content_source")] += 1
        else:
            other[f] += 1
present = lambda g: bool(g) and g in nodes and not nodes[g].get("missing")
json.dump({"root": ROOT, "files": len(nodes), "missing": missing, "sha_mismatch": mismatch,
           "edges": edges_total, "edges_without_content_fields": dict(other),
           "content_sources": {str(k): {"edges": v, "in_archive": present(k)} for k, v in sources.items()},
           "premises": [{"file": k[0], "shape": list(k[1]), "G": k[2], "M0": k[3], "content_source": k[4], "edges": v}
                        for k, v in sorted(premises.items(), key=str)],
           "nodes": nodes}, open(sys.argv[2], "w"), indent=1)
print(f"{edges_total} edges in {len(set(k[0] for k in premises) | set(other))} edge files; "
      f"{len(set(k[1:4] for k in premises))} distinct (shape, G, M0) premises; "
      f"{sum(v for k, v in sources.items() if not present(k))} edges cite a content source not in the archive")
print(f"{len(nodes)} files in the chain, {len(missing)} missing, {len(mismatch)} digest mismatches")
for f in sorted(nodes):
    n = nodes[f]
    tags = {k: n[k] for k in ("status", "threshold_bits", "analytic_tail_lower_bits", "edge_count",
                              "analytic_extension_not_independently_audited", "exploratory") if k in n}
    print(f"{f}: {n.get('bytes')} B, {len(n.get('deps', {}))} deps, " +
          ", ".join(f"{k}={v}" for k, v in tags.items()) +
          "".join(f", {k}={n[k]}" for k in n if k.startswith("n_")))
