# The reach of polynomial columns at index eight

*Queue item B17, 5 December 2026 (Claude). Labels follow AGENTS.md.*

B13 and B11 measured the open index-eight corners against the generic 90,933-column pool. That pool is almost entirely of low degree: 90,044 columns have degree below 50. This note asks two questions. Which failing corners does no polynomial of any degree certify? Which ones would a high-degree column certify?

## Why position labels add nothing to the LP

The queue entry proposed adding Kummer-label point capacities. Two observations show that this gives no new input. *Algebraic.*

- **Rough primes.** The LP of the paper's Appendix C, as implemented in `verification/check-octic-distinct-rows.py`, bounds the row variable $y_r$ by the weighted cover at each point of row $r$. Its dual is a choice of point weights $w_P\ge0$ with row sums $c_r$ and $\sum_Pw_P\operatorname{ord}_PF\le D_F+t$ for every column. That is exactly the adversary's split of each row's rough part among the labels $(s,r-s)$. The label split is already in the LP.
- **Smooth primes $p\le7$.** By gcd localization, a prime power $p^a\mid n-r_p$ without a carry at levels $1,\dots,a$ also forces $p^{a\mu}\mid F(j,k)$. The carrying part $E_p$ contributes to $\binom nj$. The canonical divisor needs $\sum_p\log E_p\ge(2-o(1))\log n$. The frontier corners have $\sum_p(1-z_p)\ge2$, though, and a carry at every level costs nothing (it only needs $j\bmod p^{a_0}>r_p$). So the adversary takes $E_p=P_p$, and no smooth capacity is forced. Plasma's restriction $j\bmod P_7>2$ is a consequence of a column inequality, not an extra input.

The useful question is therefore the one above: what polynomial columns can do at all.

## Curve obstructions: no polynomial of any degree

Plasma's [all-degree obstruction](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_8_curve_obstruction) gives point weights $w_P$ with row sums $c_r$, covered by lines with total coefficient below one. By Bézout, every nonzero $F$ then has $\sum_r\mu_rc_r\le\deg F$. This generalizes to irreducible curves $C$ of degree $d_C$: if $w_P\le\sum_{C\ni P}\lambda_C$, $\sum\lambda_Cd_C<1$, and each listed curve has weighted incidence at most $d_C$, then no polynomial column has positive gain.

`curveobs.py` (copied below as `verification/octic-b17/curve-obstruction-screen.py`) solves this as an LP. It uses all 294 lines through two or more of the 36 grid points and the 5,896 irreducible conics through six or more. *Floating-point screen.*

| Class | Corners | Failing for the pool | Obstructed (lines) | Obstructed (lines and conics) | Unobstructed failing |
|---|---:|---:|---:|---:|---:|
| $14752$, rows $(0,1,2,3)$ | 466 | 294 | 87 | 102 | 192 |
| $72226$, rows $(2,1,1,0)$ | 348 (bad) | 348 | 0 | 0 | 348 |

Every obstructed corner fails for the pool, as it must. At 14752 the least cover value is $.931$.

**Exact certificate.** At the 14752 corner $z=(.2752,.2918,.3185,.2642)$, `verification/octic-b17/check-curve-obstruction.py` verifies an obstruction in rational arithmetic. It checks 12 curves, exact row sums, coverage and incidences, curves that meet no unlisted grid point, and irreducible conics. The total is $\sum\lambda_Cd_C=.93097<1$. *Algebraic proof, given the corner.* So at 14752 the record frontier must be raised before any polynomial divisor argument can work. Here 102 corners are obstructed, and lowering the polynomial degree bound is not the issue. The 14752 corners look like Plasma's profile $(1,3,0,2)$, with one prime on each of rows $0$–$3$.

## High-degree columns: an asymptotic existence test

A column is taken as a product of curve factors $\prod C^{ta_C}$ times a residual interpolant $G$. The interpolant has multiplicity $tR_P$ with $R_P\ge m_{r(P)}-\sum_{C\ni P}a_C$. If the residual system has its expected dimension, $G$ exists in degree about $t\|R\|_2$. Normalize $\sum_rm_rc_r=1$. A column with positive gain then exists for large $t$ when

$$
v=\min\Bigl(\sum_Ca_Cd_C+\|R\|_2\Bigr)<1 .
$$

This is a second-order cone program (`asym.py`, copied as `verification/octic-b17/asymptotic-columns.py`, with cvxpy and Clarabel). *Bounded experiment.* It assumes that the residual system is non-special. That has to be checked by an exact jet rank at a concrete degree, and the family has to be shown not to vanish at the actual point, as in Plasma's index-eight interpolation certificate.

| Class | Corners tested | $v<1$ at the corner | Least uniform raise for $v<1$ (median, 90th percentile, max) | Pool's uniform raise (B13/B11) |
|---|---:|---:|---|---|
| $72226$ | 348 | 139 | $.0017$, $.0052$, $.0095$ | about $.03$ |
| $14752$ (failing) | 294 | 89 of the 192 unobstructed | $.0070$, $.0364$, $.0495$ | $.021$, $.049$, $.066$ |

At 72226, high-degree columns cut the needed uniform raise by a factor of three to fifteen. With per-prime thresholds from the same test, 152 of the 348 screen corners close with one existing edge (1,102 edges: Chhoda's 470 and the 632 wide edges of the B11 handoff), against 15 with the pool.

**Codex's residual frontier.** Codex's B11 refinement replaced the 348 corners with 4,728 and closed 3,552 of them exactly. That leaves 1,176 in `verification/octic-72226/remaining-corners.json`. On those 1,176:

- **735** have $v<1$ at the corner itself. A high-degree column would close them with no new alternative.
- The other **441** need a uniform raise of at most $.0070$ (90th percentile $.0039$).
- **None** has a line-and-conic obstruction (least cover value $1.027$). This agrees with Codex's B15 test at the hard corner.

No edge in the 1,102 applies to the 441 corners: each lies on or above some target of every edge, since the frontier was already branched on edges. So they need new alternatives. The raise they need is now under $.007$, against about $.03$ before (`asymptotic-branching.py`).

**Concrete degree.** At the best screen corner, $(.4990,.3235,.6233,.0248)$ with $v=.9930$, rounding the optimal curve exponents and multiplicities at scale $t=400$ gives a column of degree 398 with gain $+.49$. Its residual interpolant has 14,187 point conditions (`concrete-degree.py`). An exact rank modulo a prime at that size is feasible with python-flint.
## What this changes

- **14752** cannot be closed by polynomial columns at its record frontier. The 102 obstructed corners need stronger Padé alternatives, or an input that is not a polynomial divisor (for example a value bound at the actual column). Raising the frontier at those corners matters more than more columns there.
- **72226** has no curve obstruction. If the asymptotic count is right, high-degree columns close 735 of the 1,176 residual corners outright. They also shrink the remaining gap to under $.007$, the scale that the B16 shape search reached. The concrete next step is to build one such column exactly, with an exact jet rank modulo a prime and nonvanishing at physical points, at a residual corner where $v<1$ (queue item B18).

## B18 checkpoint: an exact column at a residual corner

*5 December 2026 (Claude).*

**Correction to the framing above.** A nonzero residual $G$ always exists, because it has fewer conditions than monomials. Non-speciality is not needed for existence. What it is needed for is nonvanishing at the actual point $(j,k)$. Plasma's [jet-nonvanishing lemma](https://erdosproblems.ai/wiki/research/erdos_699/methods/details/jet_nonvanishing) says this: if the jet map on symmetric polynomials of degree $\le D$ is surjective, then an integer family of degree $\le D+1$ with the prescribed multiplicities has no common zero with $X+Y>7$. Its proof is short: a common zero $P$ would make $s(P)=X+Y$ an eigenvalue of multiplication by $s$ on the local jet algebra, whose eigenvalues are $0,\dots,7$. Full row rank modulo one prime proves surjectivity. *Reported proof, read and checked here.*

Surjectivity fails if a listed curve carries more residual mass than its restriction can absorb, that is, if $\sum_{P\in C}R_P>d_CD+1$. The tightly packed first roundings failed in exactly this way, with deficits of 11 and 13 that fall by one per added degree. `asymptotic-columns.py` now also imposes $d_CD_G\ge\sum_{P\in C}R_P$ (switch it off with `CURVECAP=0`). Asymptotically these constraints never bind: the counts stay at 735 of 1,176.

**The column.** At residual corner 1175, $z=(.4990,.3235,.6233,.0248)$ with $v=.99304$, `verification/octic-b18/jet-rank-sym.py 1175 350 0` rounds the symmetric optimum at $t=350$ with the curve caps.

- Row multiplicities are $m=(75,24,81,86,69,57,49,43)$.
- The curve factors are coordinate lines only, $H=\prod_{a=0}^{3}((X-a)(Y-a))^{h_a}$ with $h=(35,30,24,12)$, of degree 202. They are nonzero at every physical point, since $j,k\ge9$.
- The residual has degree 143.
- The symmetric jet matrix is $5249\times5256$ and has **full row rank modulo $2147483629$**. *Computed exact certificate (python-flint, about 15 seconds).*
- So a family of degree $202+143+1=346$ exists with no common zero at physical points. Its gain is $\sum m_rc_r-346=+.279$.

The data are in `column-1175-t350.json`. This one column has positive gain at 10 of the 1,176 residual corners.

**Height.** Jet entries are below $8^{143}$, so the Hadamard bound on the adjugate is about $5249\cdot436\approx2.3\cdot10^6$ bits. The cutoff is then about $\log_2n\gtrsim2.3\cdot10^6/.279\approx8\cdot10^6$. The paper's finite range at index eight reaches $n\le2^{1698583}$, so this column alone leaves a height gap of a factor of about five. Rescaling does not close it. Gain grows like $.0059t-1.75$ while the Hadamard bound grows like $t^2$, so the best ratio is at $t\approx600$, with cutoff about $2^{3.8\cdot10^6}$. Bridging the gap needs a sharper coefficient bound than Hadamard, or a longer finite range at index eight.

**How far dense linear algebra reaches.** The cone values $v$ of the 735 corners are distributed as follows: 11 are below $.994$, 47 below $.996$, 177 below $.997$, 403 below $.998$ and 564 below $.999$. Positive gain needs $t\approx2.1/(1-v)$. The symmetric matrix grows like $t^2$: about 12,000 rows at $v=.996$ and about 21,000 at $.997$ (minutes and a few GB with flint). At $.998$ it already has about 47,000 rows, which is out of dense reach. So about 177 corners are reachable this way. The others need either new alternatives that raise them (which also raises $1-v$) or structured linear algebra.

### Heights of the high-degree column

`verification/octic-b18/height-scan.py` computes, for each scale $t$ at corner 1175, a provable column-Hadamard bound. It is the sum of the largest $M$ column norms of the jet matrix, which bounds every maximal minor and every adjugate entry. The scan compares that bound with the gain. To stay inside the paper's finite range $n\le2^{1698583}$, the ratio gain$/\log_2H$ must be at least $5.89\cdot10^{-7}$.

| $t$ | Column degree | Gain | Column-Hadamard bound (bits) | Gain$/\log_2H$ |
|---:|---:|---:|---:|---:|
| 350 | 346 | .279 | $1.18\cdot10^6$ | $2.4\cdot10^{-7}$ |
| 450 | 447 | .923 | $2.59\cdot10^6$ | $3.6\cdot10^{-7}$ |
| 500 | 495 | 1.161 | $3.42\cdot10^6$ | $3.4\cdot10^{-7}$ |
| 550 | 544 | 1.423 | $4.47\cdot10^6$ | $3.2\cdot10^{-7}$ |
| 600 | 594 | 2.084 | $5.92\cdot10^6$ | $3.5\cdot10^{-7}$ |

The bound is therefore short by a factor of about $1.7$. At $t=350$, the floating-point $\log_2|\det|$ of a maximal minor is $9.0\cdot10^5$, against the row-Hadamard bound of $1.38\cdot10^6$ (`logdet-vs-hadamard.py`). *Bounded experiment.* So exact heights gain only a further factor of about $1.3$. The effective lever is the frontier. At $t=450$ the gain rises by about $274\delta$ under a uniform raise $\delta$, so a raise of about $.002$ at this corner already brings the column inside the finite range.

Across the 1,176 residual corners, take the cone value $v\le.99$ as a proxy for "a high-degree column fits inside the finite range". At corner 1175 it is conservative: there a raise of about $.002$, which takes $v$ only to about $.991$, already suffices. The uniform raise needed to reach $v\le.99$ has median $.0102$, 90th percentile $.0152$ and maximum $.0180$ (`raise-to-target-v.py`, data in `raise-to-v99-72226.json`). That is about a third of the roughly $.03$ that the column pool needs.

**Where this leaves 72226.** No polynomial barrier exists. High-degree columns with exact certificates exist. To close the class at all heights they need new alternatives of about one hundredth at the residual corners, a target three times smaller than before. The B16 tools (joint clause, wide shapes) reached deficits of a few thousandths against the old thresholds. They are now worth re-running against these thresholds.

## B19: the eight seeds do not reach the residual corners

*5 December 2026 (Claude). Bounded experiment.*

`verification/octic-b19/thresholds-v99.py` computes, at each of the 1,176 residual corners, the least value of each coordinate alone that brings $v\le.99$. The median raises are $(.040,.044,.044,.034)$ for $(2,3,5,7)$, with maxima about $.075$. These are larger than the pool's one-coordinate thresholds of about $.03$ (Codex's B14 at the hard corner). High-degree columns gain from raises spread over several primes, as in the uniform gauge, not from one coordinate at a time. A single edge raises one coordinate per child, so it gains little from them.

The B16 shape search was re-run against these thresholds. That is `verification/octic-b16/joint-clause-search.py`, now taking a threshold file, with four runs of 400 shapes per seed, $c\le120$, $e\le5c$. Only **147 of the 1,176** residual corners lie in the excluded region of any sampled clause. The best axis margin is $-.0185$, and the median among those 147 is $-.040$. By Lehmer's theorem these eight seeds are all the smooth seeds for the split $\{3,5\}\mid\{2,7\}$, so their two-term Padé alternatives are exhausted at this frontier. New raises at $72226$ need a different source: joint clauses across sources, as in Plasma's 790 clauses at nine, or finite-height information.

**Heights by another route.** Plasma's index-nine proof needs polynomial heights of $10^{2.4\cdot10^8}$ and closes the gap with an unconditional finite exclusion to $10^{241547629}$, built from prime-pair strips. At index eight the finite range is the paper's $2^{1698583}$. Extending it to about $2^{4\cdot10^6}$ would make the B18 column at corner 1175 sufficient as it stands. That is B20.

## B20: the finite range at 72226 extends cheaply

*5 December 2026 (Claude). Computed exact certificate on top of the paper's reported range.*

The paper's Section 7.1 raises a lower bound for a counterexample by CRT steps. Chhoda's archive shows the index-eight range came from one such step, from $2^{1273943}$ to $2^{1698583}$ (`audit_eight_finite_1500000.json`, 278 seconds). It then stopped; nothing stalled. A step needs only the canonical divisor. In a bad triple, $q\ge((n-1)/4)^2$ and every prime factor of $q$ is below eight, so

$$
\Bigl(\tfrac{n-1}4\Bigr)^2\le\prod_{p\le7}p^{v_p\binom n8}=\prod_pM_pC_p,
$$

with $M_p=p^{v_p(n-r_p)}$ and the class constants $C_p$ (for $72226$: $C_2=2^{-3}$, the others 1). The coupled cover with $h=10$ gives boxes with $\sum k_p=16$ and $M_p\ge n^{k_p/10}$. For each box, the least $n>2^b$ in the CRT cell bounds every counterexample from below.

`verification/octic-b20/crt-bootstrap.py 72226 1698583 10 3` uses gmpy2 for the exact CRT on 745 boxes per step. Each step multiplies the exponent by about $1.6$:

| Step | From (bits) | Least box $(k_2,k_3,k_5,k_7)$ | New bound (bits) | Seconds |
|---:|---:|---|---:|---:|
| 1 | 1,698,583 | $(5,2,1,8)$ | 2,717,727 | 191 |
| 2 | 2,717,727 | $(7,6,1,2)$ | 4,348,355 | 342 |
| 3 | 4,348,355 | $(4,9,1,2)$ | 6,957,362 | 622 |

**So ES(8) holds in the class $72226\bmod88200$ for every $n\le2^{6957362}$**, given the paper's reported $2^{1698583}$. The least representatives' SHA-256 digests are in `bootstrap-72226.json`.

**Consequence for B18.** The corner-1175 column has column-Hadamard height about $1.18\cdot10^6$ bits. The bounded factors of the non-maximal rows add about $10^4$ more. With gain $.279$ its cutoff is about $\log_2n\approx4.3\cdot10^6$, inside the new range. So this residual corner is closed at all heights. That is conditional on the residual frontier's premises (Codex's content premises and joins) and on a full accounting of the constants, which a checker still has to record. More generally, heights stop being the constraint at index eight: each CRT step is cheap, and the method applies to every class.

## B21: exact columns cover 134 residual corners

*5 December 2026 (Claude). Replayed certificates (rank modulo a prime) on the residual frontier, which is conditional on its premises.*

`verification/octic-b21/greedy-cover.py cone-values-72226.json .997 16000` repeats one step: take the uncovered residual corner of least cone value $v<.997$, find the least $t$ (step 25) whose rounded symmetric column has positive gain and a surjective symmetric jet matrix with at most 16,000 conditions, and mark every residual corner where that column's gain is positive. It tried 68 corners and certified 18 columns, of degrees 321 to 674, which cover **134 of the 1,176 residual corners**. `check-cover.py` rechecks every gain in integers (units of $10^{-4}$) and that each column records full rank modulo $2147483629$.

| Column at corner | $t$ | Degree | Conditions | Corners covered |
|---:|---:|---:|---:|---:|
| 4 | 675 | 671 | 14,875 | 34 |
| 1159 | 500 | 497 | 11,024 | 24 |
| 385 | 675 | 674 | 15,743 | 18 |
| 949, 436 | 600, 675 | 598, 674 | 13,799, 15,744 | 8 each |
| 13 others | 325–625 | 321–620 | 4,486–15,749 | 42 |

**Heights.** A covered corner closes at all heights only when its cutoff, about $(\log_2H+10^4)/\text{gain}$ bits, lies inside the verified range. `cutoffs.py` recomputes each column's column-Hadamard bound $\log_2H$, which ranges from $9.3\cdot10^5$ bits ($t=325$) to $7.6\cdot10^6$ ($t=675$). The gains at the corners a column covers are often tiny. Only 8 of the 134 corners (1153–1159 and 1175) have cutoffs below $2^{6957362}$. The median cutoff is $2^{5.9\cdot10^7}$, and the largest is $2^{6.2\cdot10^{10}}$. Further CRT steps would bring in 16, 25, 39, 55 and 77 corners at $1.1$, $1.8$, $2.9$, $4.6$ and $7.4\cdot10^7$ bits. *Estimate, not a full constant accounting.* Five such steps have since run (`verification/octic-b20/bootstrap-72226-continued.json`, about 3.7 hours in all). They give ES(8) in $72226\bmod88200$ for every $n\le2^{72953120}$, and `cutoffs.py 72953120` puts **77 of the 134 covered corners** inside the range (log `cutoffs-72953120.log`). The other 57 need up to $2^{6.2\cdot10^{10}}$.

The cover stalls at $v\approx.9964$. Of the remaining 50 corners tried, 46 need more than 16,000 conditions before the gain turns positive, and four (851, 852, 853, 1016) have positive gain but rank deficit 1 or 2 (records in `failed/`).

**Why the deficit.** `left-kernel.py 851 675 0` finds a single dependency, supported on the lines $X=0$ and $Y=3$ and their mirrors. Each of these lines carries residual load exactly $D+1=250$, which the per-curve cap allows. But a symmetric polynomial restricted to $XY(X-3)(Y-3)=0$ has only $n_{\rm sym}(D)-n_{\rm sym}(D-4)=498$ degrees of freedom, against $499$ conditions. The parallel lines $X=0$ and $X=3$ meet at infinity, so the leading coefficients of the two restrictions agree. The rounding saturates many lines at once (at 851: both coordinate pairs, $X=3$, $Y=3$ and the row $X+Y=4$), so the asymptotic curve caps are effectively binding. Leaving two units of slack per line costs about $1.5$ in gain. Recovering that needs $t\approx1100$ and about 40,000 conditions, beyond dense rank.

**Castelnuovo peeling is too wasteful alone.** If a line carries load at most $D+1$, surjectivity in degree $D$ follows from surjectivity of the residual (multiplicities lowered by one on the line) in degree $D-1$. A peeling sequence is an exact certificate with no matrix. But greedy peeling at corner 4 (`line-peeling.py 4 T`) needs slack 19, 36 and 70 at $t=675$, 1350 and 2700, a constant 7% of the degree, against a margin of $1-v\approx.35\%$. Pure line peeling therefore never certifies these columns. A hybrid does not rescue it. `hybrid-peeling.py 4 1350 0,1,2` peels symmetric line pairs, rows and the diagonal with exact symmetric trace counts, taking the least waste first and stopping when the monomial surplus runs out. At $t=1350$ (gain $2.647$), spending one or two units of the gain as degree slack lowers the 60,015 symmetric conditions only to 42,422 or 36,090. Dense rank at that size needs about 15–30 GB and hours per column on this machine (32 GB, flint), for a band of corners with $v$ between $.9964$ and about $.997$.

So dense columns close the corners with $v\lesssim.9964$ and stop there. The other 1,042 residual corners need either a certificate that scales (B22) or new alternatives (the 441 corners with $v=1$).

## Replay

All scripts are in `verification/octic-b17/` and run from that folder, with NumPy, SciPy, SymPy and cvxpy (Clarabel).

- `enumerate-conics.py` writes `conics6.json`, which lists the irreducible conics through six or more grid points.
- `curve-obstruction-screen.py FRONTIER ROWS 1 OUT` runs the floating-point curve screen.
- `asymptotic-columns.py FRONTIER ROWS OUT [SELECTION]` computes the cone value $v$, and `asymptotic-raise.py` the least uniform raise.
- `asymptotic-edge-closure.py` and `asymptotic-branching.py FRONTIER SELECTION DEPTH` (environment variable `W14`, the archive's `w14` directory) run the edge tests. The 441 residual corners without an asymptotic column are listed by index in `residual-72226-without-asymptotic-column.json`.
- `make-obstruction-certificate.py` builds the rational certificate, and `check-curve-obstruction.py curve-obstruction-14752.json` verifies it exactly.

For 14752 the frontier is the `by_rows` entry $(0,1,2,3)$ of `w14/weighted89_eight_postquad_frontier.json`. `frontier-72226-bad.json` holds the 348 screen corners of the B11 handoff. The residual frontier is Codex's `verification/octic-72226/remaining-corners.json`.

B21 scripts run from the repository root: `verification/octic-b21/greedy-cover.py VALUES VMAX CMAX` (resumes from `cover.json`; log in `greedy.log`), `check-cover.py`, `cutoffs.py [RANGE_BITS]` (writes `cutoffs.json`, about 40 minutes), `left-kernel.py CORNER T SLACK`, `line-peeling.py CORNER T` and `hybrid-peeling.py CORNER T SLACKS`. Setting the environment variable `CAPSLACK` in `verification/octic-b18/jet-rank-sym.py` leaves that many units of slack in every curve cap; the default 0 reproduces the recorded columns.
