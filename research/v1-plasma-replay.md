# V1: independent replay of the claimed closures at seven and nine

*4 December 2026. Status: index seven fully replayed, index nine full witness run in progress. Replayed computation of Plasma's retained records. This is not a review of the deductions those records encode.*

## What was run

- **Source.** The repository https://github.com/plasma-ai/erdos was cloned into `../plasma-erdos`, at the pinned revision `6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d` (16 November 2026, "Release the claims and public work of 2026-11-16"). The clone used `--filter=blob:none`. Three PDF files under `library/` failed on Windows path length; none is used by the replay.
- **Environment.**
  - Windows 11 with Python 3.14.10.
  - A fresh `.venv` with the pinned requirements `numpy==2.5.3`, `python-flint==0.9.0`, `mpmath==1.3.0` and `gmpy2==2.3.1`, from `wiki/research/erdos_699/evidence/assets/erdos_699_interpolation_requirements.txt`.
- **Windows shim.** Plasma's drivers use `fcntl.flock` and `multiprocessing.get_context('fork')`, and neither exists on Windows. The shim in [plasma-replay/win-shim](../verification/plasma-replay/win-shim/) is put on `PYTHONPATH`. It makes `flock` a no-op and turns every `fork` pool into a serial in-process pool. The work of each job is unchanged and only the scheduling differs. Serial execution is also why the lock has no competitor.
- **Code inspection before running.** The scripts import only the standard library, NumPy, python-flint, mpmath and gmpy2, plus sibling `erdos_699_*` modules. They make no network calls. The only subprocess is each `*_complete.py` running its sibling `*_height_cover.py`. Outputs go to the git-ignored `tmp/erdos699/` or overwrite the repository's own JSON records.

## Results

| Check | Index 7 | Index 9 |
| --- | --- | --- |
| `*_complete.py --quick`: rebuild the combined report, compare with the retained `*_complete.json` | pass, 16 s | pass, 397 s |
| `*_finite_intervals.py`, then `*_finite.py`: regenerate the finite certificates, then `git diff` against the pin | identical, 3 s + 0 s | identical, 135 s + 1 s |
| `*_complete.py` (full): regenerate every joint witness sequence, compare counts and SHA-256 sequence digests | pass: 187 direction records, 9,811,438 witnesses, every count and sequence digest equal; 6,706 s serial | running (75 of 321 directions after 100 min serial) |

The quick reports restate the claim's structure:

- **Index 7.** There are 258 joint sources (43 direct, 215 sparse), 122,868 initial witnesses and 9,811,438 joint witnesses. The tail starts at $n-6>10^{10^8}$. The finite exclusion runs through $10^{100000001}$ and consists of 18,000 certified intervals, 28 exact residual rows and 41,740 exact columns. The Farkas certificate has 3,388 leaves.
- **Index 9.** There are 790 joint sources (350 sparse), 299,324 initial witnesses and 11,599,987 joint witnesses. The tail starts at $10^{241547627}$. The finite exclusion runs through $10^{241547629}$, with 607,975 certified intervals through $10^{122}$, 13 exact residual rows and 6,762 exact columns. The Farkas certificate has 24,322 leaves.

SHA-256 of the main retained files at the pin:

| File | SHA-256 |
| --- | --- |
| `erdos_699_index_7_complete.json` | `cc13cde6567f828efad007f59ea29e4521bd0c29a37b1478f7ee5f2c520dc214` |
| `erdos_699_index_9_complete.json` | `d4e59f223853afcba2b530c7c802c5152a2c65abf169b8711618a96cf52a7284` |
| `erdos_699_index_7_height_cover.json` | `dc22562fb8aa8f8a3089935dc2eb8ec5b0553b6b7e7741c8f8e4f620665b67ea` |
| `erdos_699_index_9_height_cover.json` | `6fd581016ef930f87e74afc2fa018aea377685be829f07f7b59ba0e69b558c3c` |
| `erdos_699_compact_prime_prefix.py` | `ec40264b28f80df0dd0ee885f3395d490e3ad7a217cb3e7d55ce06d75a005190` |

## What this does and does not establish

- **Established.** On an independent machine and operating system, the retained certificates at the pin regenerate exactly. This covers the finite intervals, the exact residual rows and columns, the polynomial (Farkas) certificate and the joint witness sequences (in full at seven; at nine the full regeneration is still running, and only the retained record's bindings were checked so far). The combined checkers' consistency assertions all pass: source sets, endpoint bindings, the height caps that link the finite range to the tail, and the coverage of the polynomial forest.
- **Not established.**
  - The correctness of the analytic deductions that turn these certificates into a proof. Examples are the source clauses, the numerical source bounds and the interpolation framework.
  - The modular interpolation ranks, which the drivers reuse and do not recompute. The finite records state `new_ranks_recomputed: false`.
  - The van Doorn–Rocca premise for large $i$ is not part of indices seven and nine.

  The claim page still records the claims as pending review at tier 0. A replay that reproduces the records is evidence against computational error and against tampered records. It is not a referee report.
- **Effect on the frontier.** None. The frontier $\{3,4,5,6,8\}$ already took seven and nine as closed on Plasma's claim. That dependence is now supported by an independent computational replay, while the review of the deductions remains open (parked P5).

## Replay

From the clone root, in Git Bash:

```
export PYTHONPATH=<this repo>/verification/plasma-replay/win-shim
.venv/Scripts/python.exe wiki/research/erdos_699/computations/erdos_699_index_7_complete.py --quick
.venv/Scripts/python.exe wiki/research/erdos_699/computations/erdos_699_index_9_complete.py --quick
(cd wiki/research/erdos_699/computations && ../../../../.venv/Scripts/python.exe erdos_699_index_9_finite_intervals.py && ../../../../.venv/Scripts/python.exe erdos_699_index_9_finite.py)
git diff --stat -- wiki/research/erdos_699/computations     # expect no output
.venv/Scripts/python.exe wiki/research/erdos_699/computations/erdos_699_index_7_complete.py   # full mode, about 2 h serial
.venv/Scripts/python.exe wiki/research/erdos_699/computations/erdos_699_index_9_complete.py   # full mode, several hours serial
```

On Linux or macOS the shim is unnecessary. Use `.venv/bin/python` and the default eight workers.
