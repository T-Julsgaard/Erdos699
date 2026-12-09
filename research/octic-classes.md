# The octic square-centre classes and the seventh-prime overlap

The two residue classes in Chhoda's square-centre comparison have the same quadratic identity. Their weighted polynomial constraints differ because the large powers of two and three occupy opposite rows. The separate hard position pattern $(r_2,r_3,r_5,r_7)=(1,3,0,2)$ has a different obstruction, for which the actual seven-adic overlap and the next numerator row give conditional bounds.

## What closes $20826\bmod88200$

In prime order $2,3,5,7$, the positions are $(2,0,1,1)$. For $n\equiv67376\bmod88200$ they are $(0,2,1,1)$. The four residues modulo $8,9,25,49$ give the maximal positions directly. In both classes $X=(n-1)^2$ and $Y=n(n-2)$ have $X-Y=1$. If the selected power of seven at $n-1$ is $7^b$, then $7^{2b}\mid X$, while the selected powers of two and three each occur once on the $Y$ side. Thus the same seed $7-6=1$ and shape $(88,59,59)$ can supply an alternative in either arrangement. Swapping the two outer positions changes the row capacities in the polynomial step. [Chhoda §8.3 and archive](https://zenodo.org/records/23217290)

For $n\ge2^{1010000}$, the archived content premise $\log g_\delta\ge(551/20)m$ for $m\ge2000$ gives the endpoint targets $.4674,.1560,-.4949$ for $u_2,u_3,(n-1)/7^{2b}$, respectively. The negative target is for the virtual cofactor. Since $u_7^2=(n-1)(n-1)/7^{2b}$, it yields $u_7>n^{.2524}$, rounding below $(1-.4949)/2=.25255$ and absorbing the factor $1/2$ from $n-1\ge n/2$. The three-part alternative is therefore $u_2>n^{.4674}$ or $u_3>n^{.1560}$ or $u_7>n^{.2524}$.

We replayed the directed endpoint inequalities at 384-bit precision. The beta integrals are evaluated as exact positive rational sums by expanding $1-rx=(1-r)+r(1-x)$. This independently checks the endpoint comparisons from the archived content premise. It uses the retained proof of that premise and does not regenerate the prime-content computation.

The alternative changes $17$ of the $948$ old minimal lower vectors. Raising each offending vector in one of the three target coordinates and discarding dominated vectors gives exactly the new $948$ vectors. With $e_p=\log_n u_p$, a row whose selected primes form a set $S_t$ has rough capacity $\max(0,1-\sum_{p\in S_t}(1-e_p))$. In position one both $5,7$ occur, so its capacity is $\max(0,e_5+e_7-1)$. For example, in units of $1/10000$ the predecessor vector $(3365,1457,8516,1530)$ changes to $(3365,1457,8516,2524)$ in the seven branch. This raises the row-one capacity by $994/10000$. Its retained certificate has row-one weight $73/552$, and the change moves the weighted gap from $-10579/5520000$ to $20661/1840000$. The latter is positive, and the witness's bit cutoff $482$ meets its scalar inequalities.

All $948$ rational covers, gaps, norm allowances and cutoff inequalities were verified from the retained data. The largest cutoff among these records is $297923$ bits. The replay takes the archived geometric and nonvanishing data as inputs. Combined with the analytic starting height, the source joins its reported finite exclusion through $2^{1698583}$. [Retained files `w14/own/i8_cert20826_certificate.json` and `audit_i8_20826_frontier.json`](https://zenodo.org/records/23217290)

## A partial transfer to $67376\bmod88200$

The archived final screen `i8_screen_n67376all.json` lists $58$ unresolved lower corners, all with $e_2=.0047$ and $e_3$ between $.4129$ and $.5194$. These are lower bounds on boxes, rather than actual cofactors. The $7/6$ alternative already holds at every corner, since $e_3>.1560$, so it has no effect on them. Chhoda also reports a deficit between $.092$ and $.126$ at each corner for the tested alternatives omitting the prime two. [Chhoda §8.3 and archive](https://zenodo.org/records/23217290)

Use the three pair alternatives from the quintic position and cofactor estimates with thresholds $(.01,.57),(.02,.56),(.05,.52)$. Their analytic input concerns two selected factors with a nonzero gap of at most four. Here the two factors are $n,n-2$. The original height $n-4$ can be replaced by $n$ after weakening each endpoint by $1/10000$ above an effective threshold. This divides each remaining box into the following necessary lower pairs for $2,3$, taking the coordinatewise maximum with the old corner:

$$
(.0047,.5699),\quad(.0099,.5599),\quad(.0199,.5199),\quad(.0499,0).
$$

The pair estimates' starting height is an external effective input. The polynomial bounds below are exact once the alternatives hold. [Pair estimates for gap at most four](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_5_maximal_positions.md) · [The additional $.01,.57$ estimate](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_5_cofactor_range.md)

Put $H_s=(X-s)(Y-s)$ and use the explicit positive product

$$
F=H_0^5H_1^4H_2^3H_3^2H_4
$$

of degree $30$. The minimum orders on the eight rows are $10,9,8,7,6,5,4,3$. In this class the rough parts $R_t$ supported on primes at least eleven are $u_2,u_5u_7/(n-1),u_3/2$ in the first three rows, and $n-3,(n-4)/4,(n-5)/3,(n-6)/10,n-7$ thereafter. Low labels imply $\prod R_t^{m_t}\mid F(j,k)$, and $0<F(j,k)\le n^{30}/4^{15}$. Thus the limiting gain is

$$
10e_2+9\max(0,e_5+e_7-1)+8e_3-5 .
\tag{1}
$$

The same $26$ corners have positive gain in each of the first three branches, with minimum positive gains $.3577,.3297,.1097$, respectively. None of the $58$ has positive gain with the fourth lower pair using this product. Consequently the three borrowed alternatives plus (1) force $e_2\ge.0499$ in those $26$ boxes at sufficiently large heights. This leaves cases with larger $e_2$ and leaves the other $32$ boxes open in the calculation. The next subsection closes all 58 with the screen's full column pool.

The low label on $n$ also fixes a useful column quantity in this class. Let $g=\gcd(n,j)=u_2\gcd(P_2,j)$, which follows from $u_2\mid j$ and coprimality. Replace $R_0=u_2$ by $g$ in the product divisor. If $e_3\ge.4129$, the thick rows alone then give $g\le C n^{.16968}$ with an absolute computable constant. Hence the reduced denominator $n/g$ of $j/n$ is a power of two and at least $C^{-1}n^{.83032}$. The levels from $\gcd(P_2,j)$ to $P_2$ also give this lower bound on the two-power in $\binom nj$. At the corner $(.0047,.4129,.5322,.5795)$, the row-one capacity $.1117$ sharpens the denominator exponent to $.93085$.

### All 58 corners close with the screen's own columns

*Status: exact LP certificates (replayed here) that use three reported interpolation pencils and the borrowed pair alternatives. Queue item B5, 5 December 2026.* The product $F$ above is one column. The screen's column pool has 90,933 columns: explicit quartics $q(X,Y)q(Y,X)$ built from conics, and Chhoda's virtual pencils, which are pairs of interpolation polynomials with prescribed point multiplicities and a certified nonvanishing threshold. Solve the screen's linear program again at each branch corner. That is, maximize

$$
\sum_t\mu_t\,\mathrm{cap}_t-\sum_iw_i\deg P_i
\quad\text{subject to}\quad \sum_iw_i\operatorname{mult}_{(x,t-x)}P_i\ge\mu_t,\qquad \sum_t\mu_t=1,
$$

using only columns that are nonzero at every admissible column or are pencils. All $4\cdot58=232$ branch corners then have a positive gap. The least gap is $.00213$, at the corner $(.0047,.5047,.4560,.5440)$ in the third branch. At the original corners the gap is zero, as the screen reports. With explicit quartics alone the result is the same as with $F$: 26 corners in the first three branches and none in the fourth.

The certificates use nine columns. Six are explicit quartics, and their multiplicities are recomputed from the conics. Three are pencils from Chhoda's archive:

| Column | Degree | Source file | Coefficient height | Nonzero for |
| ---: | ---: | --- | ---: | --- |
| 90592 | 92 | `weighted89_eight_point_exact_01cf43400ec4.json` | 809 bits | $n\ge2^{58594}$ |
| 90920 | 90 | `weighted89_eight_postquad_point_e7f44d34e4d8.json` | 952 bits | $n\ge2^{264}$ |
| 90929 | 135 | `weighted89_eight_0112_p1_reduced.json` | 1503 bits | $n\ge2^{310}$ |

A generous constant allowance gives a height threshold below $35{,}000$ bits for every certificate. That threshold and the largest nonvanishing cutoff $2^{58594}$ are far below Chhoda's bound $2^{1698583}$ for a bad row at index eight. Hence, if the three pair alternatives hold above that height, no bad row at $67376\bmod88200$ has exponents above any of the 58 corners.

This does not yet close the class, for three reasons. The other 19,277 corners of the frontier come from a screen that Chhoda marks as exploratory; the next subsection certifies them. The three pencils are reported certificates: their covers match their recorded point requirements, but the interpolation was not regenerated here. The pair alternatives are borrowed, with an external effective starting height.

The weights were found by `verification/octic-67376/solve-branch-lp.py`, which needs scipy and takes about two minutes. The replay is part 2 of the checker in the next subsection.

### Every corner of the 67376 frontier has an exact certificate

*Status: exact certificates with constants, replayed here, for all 19,335 corners. The frontier itself, the pencils and the pair alternatives are reported inputs. Queue item B8, 5 December 2026.* The screen stores a primal LP solution for each of its other 19,277 corners, and these use 22 distinct solutions. Rationalizing the stored weights and taking each $\mu_t$ as the exact row minimum gives a positive gap at every corner. The least gap is $3.59\cdot10^{-5}$, at $(.0047,.4465,.6423,.4404)$.

The constant is computed as in the replayed $20826$ certificate. It is $1/1000$ plus the weighted coefficient bounds, the smooth valuations of the other rows and the cofactor term. The coefficient bounds are $0$ bits for $X-s$ and $Y-s$, and $-2$ bits for $(X-s)(Y-s)$, since $0<(j-s)(k-s)\le n^2/4$. A quartic gets twice $\log_2$ of its conic's coefficient sum. A pencil gets its recorded coefficient height plus $\log_2$ of its number of monomials. For the pencils that also occur in the $20826$ certificate, these bounds are slightly larger than Chhoda's Bernstein bounds. Every certificate then applies above a height of at most 135,112 bits. The largest nonvanishing cutoff among the 20 pencils used is $2^{297923}$, the same as in the $20826$ certificate. Both lie below Chhoda's bound $2^{1698583}$. The 232 branch certificates of the previous subsection have thresholds below 2,395 bits under the same rule.

Consequently, above $2^{1698583}$, no bad row at $67376\bmod88200$ has an exponent vector above any corner of the stored frontier. This holds provided the 20 pencils are valid, the frontier covers every possible exponent vector, and the pair alternatives hold. The [next subsection](#how-the-67376-frontier-was-derived) reduces the coverage to the edges' content premises.

**Replay.** `python verification/check-octic-67376.py PATH` takes 15 seconds. It checks the screen file's SHA-256 and every certificate in both parts exactly, with constants. It recomputes the covers of all explicit columns, compares each pencil's cover with its recorded point or row requirements, and lists the pencils with their digests. [Checker](../verification/check-octic-67376.py)

### How the 67376 frontier was derived

*Status: replayed derivation and replayed endpoint inequalities. The content premises of the edges are reported inputs. Queue item B9, 5 December 2026.* The archive's producer `i8_frontier_67376.py` and the log `i8_screen_n67376all.log` show where the 19,335 corners come from. Start from the record's certified frontier for the rows $(0,2,1,1)$. It has 948 corners and is the same record input as the $20826$ replay. Then branch it on each of the 1,363 square-centre edges of `i8_edges_67376_all98.json`. An edge with targets $a_p$ is the alternative $u_p>n^{a_p}$ for some target prime $p$. A corner that lies below every target is replaced by the corners that raise one coordinate to its target. Taking minimal elements after each edge, the replay gives exactly the 19,335 stored corners, and 933 of the edges change the frontier. An exponent vector above a corner that satisfies the edge lies above one of the replacement corners. So, if the edges hold, every exponent vector of a bad row above the record frontier lies above a stored corner. The earlier attempt in B8 started from the screen's 120 base corners and used the 473 edges of the later `wide98` run, which is not the source.

Every edge is Lemma alt of the paper for a seed $P-Q=1$ with one side composed of the centre primes $5,7$ on $n-1$ and the other of $2,3$: the seeds $6/5$, $7/6$, $8/7$, $25/24$, $36/35$, $49/48$ and $4375/4374$ all occur. The centre primes use the square-centre transfer. The checker verifies in 384-bit ball arithmetic each inequality that `check-eight-frontier.py --pade` verifies for the single $20826$ edge: $\Omega>0$, $Z>0$, the large-$m$ and small-$m$ conditions at the recorded $M_0$, and for each prime the endpoint and small-$m$ margins. For a centre prime with stored target $t$ it uses the ordinary threshold $2t-9998$, whose doubling slack is $1/10000$. All 1,363 edges pass. The least large-$m$ margin is $2.9\cdot10^{-5}$, since each $M_0$ is the least admissible value, and the least endpoint margin is $69$ in natural-log units.

The content premise is not checked here; B12 [certifies it](#content-certificates-for-the-67376-edges), with a raised start for some shapes. Each edge takes $G$ equal to $49/50$ of its shape's asymptotic content rate, rounded down to $1/1000$. The archive has no certificate that $\log D_m\ge Gm$ for $m\ge M_0$ at these 1,363 shapes. At $20826$ the corresponding premise is an archived exploratory computation over $2000\le m\le10^6$ plus an analytic tail.

*Consequence.* With B5 and B8, no bad row at $67376\bmod88200$ exists above $2^{1698583}$, and Chhoda's height theorem covers the rows below. This is conditional on four reported inputs:

1. the record frontier for these rows, which the $20826$ closure also uses;
2. the content premises of the 933 active edges;
3. the 20 interpolation pencils;
4. the three borrowed pair alternatives.

The class is one of the 127 that Chhoda leaves open at index eight, and the one the paper says its method could not treat.

**Replay.** `python verification/check-octic-67376-edges.py PATH`, with `PATH` the `w14` directory extracted from `erdos699_computations.tar.xz`, takes about a minute and needs numpy and python-flint. It checks the input digests, ties the 948 corners to the record file, replays the derivation, and checks every edge. It also recomputes each shape's asymptotic content rate and confirms the recorded $G$. [Checker](../verification/check-octic-67376-edges.py)

### Content certificates for the 67376 edges

*Status: replayed certificates, plus an exact CRT computation on top of the paper's reported range. Queue item B12, 5 December 2026 (Claude).*

The archived premise is false as stated for some shapes. With $S=c+e$, the content $D_m$ is the product, over the selected slopes $t$, of the primes in $(l_tm,(Sm-2)/t]$. At $(31,24,8)$, with every $t$ included, $\log D_m/m=3.6792$ at $m=2006$, against $G=3.6936$. `premise-failures.py` finds such an $m$ for 354 of the 447 shapes whose certificate starts above the recorded $M_0$. The largest gap is $.083$, at $(93,77,31)$ with $m=2163$ ($7.574$ against $G=7.608$); only the first 50 failing $m$ of each shape are tested, so 354 is a lower bound. These are small-$m$ fluctuations. Above a slightly larger $M_0'$ the premise holds, and each edge's inequalities can be rechecked with $M_0'$.

`content-certificate.py` proves $\log D_m\ge Gm$ for all $m\ge M_0'$ at each of the 1,363 shapes, truncating at $T=1000$. It uses four ranges:
- **Exact, $m\le10^7$.** Blocks $[L,R]$ use the primes in $(Rl_t,(SL-2)/t]$, weighted by $\lfloor2^{24}\ln p\rfloor-1$. A block that fails even as a single $m$ is recorded, and the certificate starts after the last such $m$.
- **Table, $10^7<m\le10^8$.** The same blocks, with $\vartheta$ bracketed on a geometric grid of ratio $1+2^{-22}$ up to $1.2\cdot10^{10}$ (`theta-table.py`, a segmented sieve, 93 seconds).
- **Explicit bounds, $10^8\le m<10^{16}$.** Doubling blocks use Büthe's $\vartheta(x)>x-1.95\sqrt x$ for $1427\le x<10^{19}$ and $\vartheta(x)<x$ below $10^{19}$. Below 1427 the bound uses the constant $2.06$, checked directly; there $1.95$ itself fails, needing $2.053$ just below 1423. Where $x\ge89967803$, Dusart's $|\vartheta(x)-x|<x/\ln^3x$ is also used.
- **Tail, $m\ge10^{16}$.** Dusart's bound, monotone in $m$.

Stopping the exact sieve at $10^6$, as at $20826$, certifies only 5 shapes. The worst-case $\sqrt x$ error, summed over hundreds of slopes, exceeds the 2% margin until $m$ is about $10^8$. All 1,363 shapes certify. The least margins are $4.0\cdot10^{-9}$ per $m$ in the finite blocks, $.0019$ in the middle and $.0165$ in the tail. 916 shapes certify from the recorded $M_0$, and 447 need $M_0'$ up to $63{,}207$. The $20826$ shape $(88,59,59)$ certifies from 2000, block for block like the archive.

**Edges at the raised start.** `check-edges.py PATH BITS` reruns the B9 endpoint inequalities with $M_0'$. The small-$m$ condition $2\,\mathrm{BITS}\ln2>(M_0'+1)Z$ then needs a larger height. Above $2^{1698583}$, 37 active edges fail. Above $2^{4\cdot10^6}$, all 933 active edges hold. Two CRT bootstrap steps for this class, the B20 method with only the canonical divisor (`verification/octic-b20/crt-bootstrap.py 67376 1698583 10 2`), give **ES(8) in $67376\bmod88200$ for every $n\le2^{4348354}$**. They start from the paper's reported $2^{1698583}$. At that height all 933 active edges hold. Two inactive edges would need about $2^{2\cdot10^7}$; they do not change the frontier.

*Consequence.* The content premises are no longer a reported input for $67376$. The class is closed at all heights, conditional on three reported inputs: the record frontier, the 20 pencils and the three pair alternatives. It also rests on the reported finite range $2^{1698583}$, from which the bootstrap starts. The corner certificates of B5 and B8 apply above $2^{135112}$ and the pencil cutoffs are below $2^{297923}$, so the higher starting height costs nothing. [B22](#pencils-and-pair-alternatives-for-67376) later replays the pencils and replaces the pair alternatives with explicit ones.

The same false premise affects the edges behind the $72226$ residual frontier (B11). Those 2,257 edges assume content at $49/50$ of the rate too, and should be rechecked with `content-certificate.py`.

**Replay** (repository root; needs numpy and python-flint):
- `python verification/octic-b12/theta-table.py 1.2e10 TABLE.npz` builds the table, about 2 minutes.
- `python verification/octic-b12/content-certificate.py verification/octic-b12/all-shapes.json OUT.json 100000000 1000 TABLE.npz` certifies the shapes, about 70 minutes. The block lists are checked against the SHA-256 digests in `content-67376.json`.
- `python verification/octic-b12/active-shapes.py W14` lists the active edges, about 18 minutes.
- `python verification/octic-b12/check-edges.py W14 4348354` rechecks the edges at $M_0'$.

### Pencils and pair alternatives for 67376

*Status: replayed certificates. The pencils are exact kernels computed here, with one taken from the archive and rechecked. The pair alternatives come from Plasma's reported unequal-block Padé lemma, run here with Plasma's own code on new directions, and have explicit starting heights. The record frontier is still a reported input. Queue item B22, 5 December 2026 (Claude).*

**Pencils.** `regenerate-pencil.py` solves each of the 20 recorded interpolation systems exactly with python-flint. The systems have between 561 and 14,706 monomials. The nullities range from 2 to 15, never below the recorded 2.

The kernel basis that flint returns is not saturated, and its heights reach 18,173 bits. `certify-pencils.py` therefore works in four steps:

1. It saturates the kernel lattice, that is, it takes every integer vector in the rational kernel. Then it applies LLL.
2. It picks two short vectors $f,g$ whose gcd is a product of the lines $X-a$, $Y-a$ and $X+Y-c$ with $a\le8$ and $c\le16$. These lines do not vanish at the evaluation points $(j,n-j)$ with $9\le j\le n/2$.
3. It rechecks every point multiplicity of $f$ and $g$ exactly, through all partial derivatives below the requirement.
4. It bounds the coefficients of $R=\mathrm{Res}_X(f/G,g/G)$ by Hadamard's inequality for the Sylvester matrix on $|Y|=1$. A common zero $(j,k)$ of the quotients gives $R(k)=0$. Cauchy's root bound and $k\ge n/2$ then give the cutoff. A modular check at a random $Y=y_0$ confirms independently that $R\ne0$.

The 19 regenerated pencils have member heights from 138 to 1,524 bits:

- 14 of them lie below the recorded height. For example, the degree-107 pencil has 490 bits against 4,077 recorded.
- The other five lie at most 21 bits above it.
- Their cutoffs are at most $2^{386751}$.

The degree-155 pencil (`block_point_c79774afb46f_reduced`) is checked from its archived kernel, after mapping its symmetric coordinates $S=X+Y$, $T=XY$ back to $X,Y$. It has height 15,340 bits against 15,357 recorded. Its cutoff is $2^{4725266}$, which is twice the recorded resultant height, because the bound here does not use the symmetric coordinates. Its own regeneration is still running. The other archived kernel, `postquad_point_e7f44d34e4d8`, gives the same 602 bits as its regeneration.

**Pair alternatives.** Plasma states the three borrowed alternatives above an "effectively computable, unevaluated" threshold. They are $(.01,.57)$, $(.02,.56)$ and $(.05,.52)$, with seed $9-8=1$ and directions $(13,12,49)$, $(11,10,40)$ and $(6,5,18)$.

Plasma's index-twelve machinery evaluates such thresholds. It uses `gcd_exponent_lower`, the finite prime-interval `bootstrap` and `pair_threshold` with explicit factorial and integral constants. Run on these sources, it shows that their recorded gcd rates sit within about $10^{-4}$ of the truncated prime sums. For $(13,12,49)$ the first decay gain is only $2.1\cdot10^{-5}$. An ideal start would still need $5.6\cdot10^6$ bits. The actual gcd bootstrap stops at $m_0=24{,}726{,}779{,}281$, which puts the threshold near $e^{3\cdot10^{12}}$.

The branch LP needs much less. The 58 open corners keep positive gaps at the weaker branches $(.0047,.5399)$, $(.0199,.5099)$ and $(.0299,0)$. These follow from two alternatives:

$$u>h^{1/50}\ \text{or}\ v>h^{27/50},\qquad u>h^{3/100}\ \text{or}\ v>h^{51/100},$$

with $n=2^au$, $n-2=3^bv$ and $h=n-2$. Since $(n-2)^e\ge n^{e-1/10000}$ for $n\ge10$, they hold with exponents of $n$ weakened by $1/10000$. The branch $(.0199,0)$ fails, so the second alternative is needed.

Plasma's unmodified functions prove both alternatives through new directions, $(10,9,34)$ and $(7,6,21)$. Their gcd rates are $4099/1000$ and $2921/1000$, at 95% and 90% of the prime sums:

| Direction | Analytic gcd start | Bootstrap start | Exact intervals | Threshold |
| --- | --- | --- | --- | --- |
| $(10,9,34)$ | $m\ge10^6$ | $m_0=1000$ | 6,292 | $h\ge10^{39737}$, 132,004 bits |
| $(7,6,21)$ | $m\ge10^6$ | $m_0=1000$ | 2,268 | $h\ge10^{25446}$, 84,530 bits |

The analytic start uses the `log` $\vartheta$ mode. Both thresholds lie below Chhoda's $2^{1698583}$.

`solve-branch-lp.py` produces exact certificates for the $58\times3$ branches. The least gap is $.000644$. They use six quartics and the pencils of degrees 92, 90 and 135.

**Finite range.** One more CRT step gives ES(8) in this class for every $n\le2^{6957356}$, from $2^{4348354}$, in about ten minutes. This covers the archived pencil's cutoff.

**All together.** `check-octic-67376.py` in B22 mode reruns B8 and B5 with these inputs.

| Part | Certificates | Least gap | Largest threshold | Largest pencil cutoff |
| --- | --- | --- | --- | --- |
| B8 | 19,277 | $3.59\cdot10^{-5}$ | 111,933 bits | $2^{4725266}$ |
| B5 | 174 | $.000644$ | 5,782 bits | $2^{386751}$ |

Every threshold and cutoff lies below $2^{6957356}$.

**Update.** Pencil 16's own regeneration has since finished: nullity 2, and after saturation the same height, 15,340 bits, and the same cutoff, $2^{4725266}$, as its archived kernel. All 20 pencils are now certified from regenerated kernels. A second CRT step extends ES(8) in the class to $2^{11131760}$ (`bootstrap-67376-continued.json`).

**Record frontier, first steps.** `record-chain.py` follows the dependency digests of the record file `weighted89_eight_squarecenter_certified_frontier.json`.

- The chain has 873 files. 302 are in the archive, and every digest of a present file matches.
- The record is flagged `analytic_extension_not_independently_audited`.
- Its 23 edge files hold 3,304 edges with 474 distinct content premises. 252 of these are trivial ($G=0$).

`content-certificate.py` certifies all 474 from their recorded $M_0$, with no raised start, in 25 minutes (`record-content.log`). This uses B12's definition of the content, the selected-slope prime product. It matches every family in the chain. For the first exact block of one certificate from each family, B12's value agrees with the archived value to the archive's rounding:

| Certificate | Family | Value |
| --- | --- | --- |
| `content538` | Lemma alt | 10581.7402 |
| `small_middle_product_content_324` | AP triples | 1470.1262 |
| `small_middle_product_content_13912_strong` | AP triples | 4082.463 |
| `additional_ap_content_433` | AP triples | 2213.1384 |
| `additional_ap_content_1289` | AP triples | 5849.249 |

So the content premises of the record chain are replayed certificates. The endpoint inequalities and the frontier refinements of the chain are not yet replayed.

*Consequence.* With B9 and B12, $67376\bmod88200$ is closed at all heights, provided the record frontier for rows $(0,2,1,1)$ holds. That frontier has 948 corners and is shared with $20826$. Every computation is replayed here. The closure also uses four reported proofs:

- Chhoda's finite range $2^{1698583}$ and his Lemma alt for the square-centre edges;
- BFT Lemma 5.2 for the gcd intervals;
- Plasma's unequal-block Padé lemma;
- Plasma's numerical-threshold lemma.

**Replay** (repository root; needs python-flint, numpy and mpmath; the Plasma clone pinned at `6ca84eeb`, see the [V1 note](v1-plasma-replay.md)):

- `python verification/octic-b22/regenerate-pencil.py K OUT.json` regenerates one pencil. It takes 0.2 seconds for degree 32 and about 70 minutes for degree 160.
- `python verification/octic-b22/archived-pencil.py K ARCHIVE.json OUT.json` converts an archived kernel.
- `python verification/octic-b22/certify-pencils.py DIR OUT.json [K ...]` certifies pencils, from seconds to a few minutes each. Its result is `certified-pencils.json`.
- `python verification/octic-b22/pair-thresholds.py PLASMA/wiki/research/erdos_699/computations OUT.json` takes two seconds. With `--plasma` it reruns the original three sources; the first bootstrap alone takes about 25 minutes.
- `python verification/octic-b22/solve-branch-lp.py W14/own OUT.json` takes about two minutes.
- `python verification/octic-b20/crt-bootstrap.py 67376 4348354 10 1 OUT.json` takes about ten minutes.
- `python verification/check-octic-67376.py W14/own verification/octic-b22/certified-pencils.json verification/octic-b22/branch-certificates.json 6957356` takes about 15 seconds.

### A frontier for 67376 without the record

*Status: replayed certificates throughout; the lemmas used are reported proofs, listed below. Queue item B22, 5 December 2026.*

**What the record rests on.** For the rows $(0,2,1,1)$, the 948 record corners come from a middle-prime-5 base frontier, then the archived pairwise clauses and 51 AP-triple, 66 coincident, 6 product and 49 square-centre-product clauses. Each clause has the form "$u_p>n^{a_p}$ for some listed $p$", where $u_p$ is the cofactor of $p$ on its row. Replaying these stages from the archived files reproduces 582, 665, 806 and 948 corners, exactly as stored. The base has no certificate in the archive: `pairwise_fresh_certificate.json`, `edge37_certificate.json` and four `weighted_product_pade_*` files are missing.

**A shorter route.** `bypass-frontier.py` starts from the single corner $(0,0,0,0)$. It branches on clauses with checked inputs and closes a corner as soon as one of the screen's 583 stored primal solutions has a positive exact gap there. A closed corner is not branched further. Only clauses that change the open set are kept. 162 clauses close every corner:

| Clauses | Number | Inputs |
| --- | --- | --- |
| Pair alternatives for $(2,3)$ | 2 | B22, explicit thresholds |
| `pairwise_permuted_certificate.json` | 48 | archived pairwise Padé edges |
| `additional_coincident_prime_triples_certificate.json` | 13 | archived coincident edges, 5 and 7 on one row |
| `coefficient_coincident_prime_triples_certificate.json` | 4 | same |
| `coefficient_coincident_full_certificate.json` | 1 | same |
| `own/i8_edges_67376_all98.json` | 94 | square-centre edges, B9 and B12 |

The 590 closing certificates are checked by `check-octic-67376.py`'s exact routine with the certified pencils of B22. Their least gap is $4.6\cdot10^{-6}$, the largest height threshold is 718,507 bits and the largest nonvanishing cutoff is $2^{386751}$. All lie below Chhoda's range $2^{1698583}$. The pencil of degree 155 is not used.

So the record frontier, its 19,335-corner refinement and the B5 branch certificates are not needed at $67376$. *Replayed certificates for the branching and the gaps.*

**The clauses' own inputs.** The square-centre edges were checked in B9, with contents in B12. All 94 pass at $2^{4348354}$ with their certified starts (`edges-status-4348354.json`). The content premises of the 66 archived edges are among the 474 certified from their recorded $M_0$ (`record-content.log`). All have $M_0\ge2000$, as the prime-interval lemma needs for $t\le1000$.

Their endpoint inequalities are now replayed too (`check-archived-edges.py`). The 66 edges use one construction, the archive's unequal-degree Padé lemma, with seeds $aP-bQ=D_0>0$:

| Seeds | Edges |
| --- | --- |
| $9-8=1$, $128-125=3$, $8-7=1$, $49-3\cdot16=1$ | 48 pairwise |
| $245-243=2$, $35-32=3$ | 13 coincident |
| $4375-2\cdot2187=1$ | 5 coincident with fixed coefficients |

The lemma is stated in `unbalanced_pade_audit.tex`, and its coincident-row form in `coincident_prime_extensions.tex`, `additional_coincident_prime_triples.tex` and `coefficient_coincident_prime_triples.tex`. Its argument:

- Write the rows as $X=P^{hm}U$ and $Y=Q^{cm}W$, with $|X-Y|\le100$.
- The cleared identity $a^{hm}P^{hm}P_\delta-b^{cm}Q^{cm}Q_\delta=E_\delta$ gives $P^{hm}T_\delta=E_\delta W-b^{cm}Q_\delta(X-Y)$, where $T_\delta=a^{hm}P_\delta W-b^{cm}Q_\delta U$.
- The adjacent determinant is nonzero, so some $T_\delta\ne0$. For $m>M$ this forces $n\ge Y>\kappa e^{Zm}$.
- At the prime realizing the stripping index, $\log u_v>\tau_v\log n-L_v$.

The checker rebuilds $\Omega$, $Z$, $\kappa_1$ and $\kappa$ from the formulas in those notes:

- the Robbins factorial bound;
- the maxima of the two integrands, found from their concave logarithms;
- exact rational beta integrals.

It does not run archived code. It then checks $\Omega>0$, $M_0\Omega>\log\kappa_1$, $(\tau_v-\alpha_v)H>\max(L_v,0)$ and $(1-\alpha_v)H>K_v(M_0+1)+\log2$ for every seed prime. For unit seeds its $\Omega$ and $Z$ agree with B9's Lemma alt routine to $10^{-50}$, and its $Z$ agrees with all 66 recorded values. All 66 edges pass at $2^{1698583}$, with least large-$m$ margin $.042$ and least endpoint margin $132$. They also pass at the archive's $2^{1010000}$, with least endpoint margin $70$. *Reported lemma, replayed arithmetic.*

**Consequence.** $67376\bmod88200$ is closed at all heights. Every computation is replayed:

- the finite range to $2^{11131760}$ (B12 and B22 CRT steps, from Chhoda's $2^{1698583}$);
- the branching from $(0,0,0,0)$ and its 590 closing certificates;
- the 20 pencils;
- the content premises and endpoint inequalities of all 160 Padé clauses;
- the pair alternatives.

The proofs it relies on are reported:

- Chhoda's finite range;
- Lemma alt with the square-centre transfer, and the archive's general unequal-degree Padé lemma, which contains it for unit seeds;
- BFT Lemma 5.2 for the content intervals;
- Plasma's unequal-block and numerical-threshold lemmas for the two pair alternatives;
- the polynomial-column height argument behind the gap certificates (Chhoda; constant as in the replayed $20826$ certificate).

No archived frontier is used.

The search tried other options first:

- Pair alternatives and square-centre edges alone leave 89,422 open corners.
- Adding the pairwise edges leaves 3,538, all with $e_5+e_7<1$. The full LP gives gap $0$ at every sampled one of these.
- The coincident edges, which put 5 and 7 on one row, are therefore needed.
- The AP-triple, product and square-centre-product families are not.

**Replay.** `python verification/octic-b22/check-archived-edges.py W14 [HEIGHT_BITS]` checks the 66 archived edges in under a second (log `check-archived-edges.log`). `python verification/octic-b22/bypass-frontier.py W14 11131760` replays the stored clause list `bypass-clauses.json` in about 15 seconds (log `bypass-frontier.log`). With `--search` it rebuilds the list from all candidates. It first runs `check-octic-67376.py` in B22 mode and writes `bypass-frontier.json`.

### The same bypass at 20826

*Status: replayed certificates throughout; the lemmas used are reported proofs. B22, 5 December 2026.*

The class $20826\bmod88200$ has positions $(2,0,1,1)$: the rows of 2 and 3 are those of $67376$ exchanged. `bypass-frontier.py --20826` therefore reuses the screen's columns and primals with the rows exchanged inside `check()`. The gaps, the smooth valuations of the other rows and the cofactor term are all recomputed for these positions. The pool also includes the 18 distinct primal solutions of the archived 20826 certificate. Its 28 columns are screen columns, with equal degrees, covers and polynomials.

The two B22 pair alternatives were proved for 2 on row 0, so they are not used here. The candidate clauses are:

- the archived pairwise and coincident edges, as at $67376$;
- the square-centre edges, which hold whichever of $n$ and $n-2$ carries 2 or 3, since both lie in $Y=n(n-2)$;
- the 20826 edge $7/6$, shape $(88,59,59)$;
- AP-triple edges whose rows fit;
- one new pairwise edge found by search: $49-3\cdot16=1$ with shape $(24,14,14)$ and $G=70413/10000$, giving $u_2>n^{.3737}$ or $u_7>n^{.1209}$.

The AP form of the lemma (`additional_ap_prime_triples.tex`) is the same construction applied to the central square and the outer product, $X,Y\le n^2$. It halves the middle prime's rate and uses $\tau_v=1-2K_v/Z$. The checker's AP mode reproduces the recorded $\tau$ of all 112 archived AP edges, and all of them pass at $2^{1010000}$.

**Result.** From $(0,0,0,0)$, 195 clauses close every corner:

| Clauses | Number |
| --- | --- |
| `pairwise_permuted_certificate.json` | 50 |
| `additional_coincident_prime_triples_certificate.json` | 6 |
| `additional_ap_prime_triples_certificate.json` | 1 |
| square-centre edges of `own/i8_edges_67376_all98.json` | 136 |
| the 20826 edge $7/6$ | 1 |
| the new pairwise edge | 1 |

There are 451 exact closing certificates. The least gap is $1.2\cdot10^{-4}$, the largest height threshold is 42,849 bits, and the largest cutoff is $2^{386751}$.

The edge inputs are all replayed:

- The 58 archived and new edges pass `check-archived-edges.py --20826` at $2^{1698583}$, with least large-$m$ margin $.042$ and least endpoint margin $101$.
- All 136 square-centre edges pass at $2^{1698583}$ with their B12 starts (`edges-status-1698583.json`).
- The $7/6$ endpoints are replayed by `check-eight-frontier.py --pade`.
- The contents of $(88,59,59)$ and $(24,14,14)$ certify from $m=2000$ (`content-20826.log`). Before this, the $(88,59,59)$ content was an archived exploratory computation.

Every bound lies inside Chhoda's range $2^{1698583}$, so no CRT extension is needed. *Consequence:* $20826\bmod88200$ is closed at all heights, with every computation replayed. It rests on the same reported lemmas as $67376$, except Plasma's.

**Replay.** `python verification/octic-b22/bypass-frontier.py W14 11131760 --20826` (log `bypass-frontier-20826.log`). The bound argument only gates the threshold and cutoff checks; all values are below $2^{1698583}$. Also run `python verification/octic-b22/check-archived-edges.py W14 --20826` (log `check-archived-edges-20826.log`) and `python verification/octic-b12/content-certificate.py verification/octic-b22/content-20826-shape.json OUT.json 100000000 1000 TABLE.npz`.

### Conditional refinement at 72226

For $n\equiv72226\pmod{88200}$ the prime positions are $(2,1,1,0)$. Lehmer's first-four Pell solution test for the primes $2,3,5,7$ gives exactly eight consecutive smooth seeds with nonempty supports on opposite sides of the split $\{3,5\}\mid\{2,7\}$. The checker enumerates them with integer arithmetic. [Lehmer, Theorem 1](https://doi.org/10.1215/ijm/1256067456)

The floating-point screen runs over all eight seeds and $2\le c\le120$, $1\le d<c$, $1\le e\le5c$. It bounds the omitted content summands after $T$ by $S^2/(v_{\max}T)$, where $S=c+e$ and $v_{\max}=\max(e,c-d,d)$. Indeed $v_{\max}/(\lfloor v_{\max}t/S\rfloor+1)\ge S/(t+S/v_{\max})$, so the positive term at $t$ is at most $S^2/(v_{\max}t^2)$. The screen then uses the producer's rate to $30S$ and tests the survivors at 384-bit precision. The initial float screen guides discovery, and the directed pass gives 2,257 edges with verified endpoint inequalities and assumed content premises. The active seeds are $15/14$, $28/27$ and $225/224$.

The 212 maximal target vectors refine 211 of the screen's 348 unresolved corners. The new frontier has 4,728 minimal corners, including the 137 unrefined originals. Using columns with recorded unconditional nonvanishing and recorded virtual pencils, the LP search produces exact rational positive gaps for 3,552 of the refined corners. It uses 15 columns, and the least normalized gap is $863313/499999580000$. The remaining 1,176 are recorded in the [residual frontier](../verification/octic-72226/remaining-corners.json). These are conditional improvements to the archived screen. The content premises, column metadata and height joins still require verification for an all-height exclusion.

At the hardest original corner for the tested targets, $(.4503,.4003,.6233,.0196)$, the best checked edge is $28/27$ with shape $(101,74,83)$. Its targets for primes $2,3,7$ are $(.4475,.3969,.2245)$. It falls short by $.0028$ at two and $.0034$ at three. The next calculation is to measure the smallest one-coordinate increases that give positive polynomial gaps at this corner. Those thresholds determine whether a coefficient seed, or a stronger admissible polynomial, is needed.

**Replay.** Use the `w14` directory from [Chhoda's archive](https://zenodo.org/records/23217290), with NumPy, python-flint and SciPy installed. Run `python verification/check-octic-72226-envelope.py PATH --directed --edges EDGES.json`, then `python verification/check-octic-72226-branches.py PATH EDGES.json --output SCREEN.json`. The directed endpoint routines are shared with the $67376$ replay. [Endpoint screen](../verification/check-octic-72226-envelope.py) · [Branch and LP replay](../verification/check-octic-72226-branches.py)

#### Content audit for the 72226 refinement

B23 reuses the all-height content method from $67376$. For each edge, keep the same target vector and raise its starting $m$ if the content certificate requires it. A certificate with the same shape and a rate at least as large as the edge's $G$ can be reused. The endpoints are checked again with 384-bit balls at a height covered by the separate CRT calculation.

The pilot edge with seed $28/27$, shape $(101,74,83)$ and rate $478877/25000$ is certified at its original start $m=2000$. The exact sieve covers $m$ through $2{,}000{,}000$ in 24,200 blocks. Büthe's and Dusart's bounds cover larger $m$ with truncation $T=1000$. The block-list SHA-256 is `58f80fa5590a2a98f292f75fb1d630a8815d2c3c40e7224fbd0098386a3c77bc`. This certifies the edge premise, which by the benchmark above leaves the hardest original corner open.

The full B11 replay regenerated 2,257 distinct shapes. Of these, 29 reuse B12 certificates and pass the endpoints at $2^{6957362}$, including 16 with a raised start. No reused certificate supplies one of the 212 maximal target vectors. For eight of those maximal vectors, the analytic lower bound starting at $3\cdot10^6$ was too weak. Extending the finite check to $10^8$ with the B12 Chebyshev table certifies all eight from starts between $4445$ and $23900$. Their endpoints pass at the same height. Including the first pilot at $(101,74,83)$ gives 38 passing edges, of which 24 use raised starts. They supply nine of the 212 maximal vectors. The remaining 203 maximal-vector jobs and the frontier replay are still in progress.

With these 38 edges alone, the branch replay gives 1,266 minimal corners. There are 317 exact positive polynomial gaps and 949 open corners in this partial frontier. The least normalized positive gap is $3037131/499999580000$. These gaps still use the archived polynomial nonvanishing metadata.

**Replay.** Run `python verification/octic-b12/content-certificate.py verification/octic-b23/pilot-shapes.json PILOT.json 2000000 1000` for the first shape. For the eight maximal vectors use `python verification/octic-b12/content-certificate.py verification/octic-b23/priority-pilot.json PRIORITY_PILOT.json 100000000 1000 TABLE.npz`, with the B12 table extending to $1.2\cdot10^{10}$. Use the B11 replay above to regenerate `EDGES.json`. Run `python verification/check-octic-72226-content.py EDGES.json verification/octic-b12/content-67376.json PILOT.json PRIORITY_PILOT.json --priority PRIORITY.json --pending PENDING.json --retained RETAINED.json` to check the retained endpoints above $2^{6957362}$ and select the remaining priority shapes. The retained edge file can be used as input to the branch replay.

#### The record frontier and the polynomial height joins

The archive's 348 unresolved corners already use 470 exploratory Padé edges from `i8_edges_2110.json`. To avoid relying on those edges, start instead from the 902 corners for rows $(2,1,1,0)$ in the archived record frontier. This matches all 902 entries in `i8_frontier_base2110.json`. The record frontier itself remains an input.

Let $S_t$ be the selected primes on row $t$, and let $C_t=\prod_{p\notin S_t,\,p\in\{2,3,5,7\}}p^{v_p(t-r_p)}$. The class fixes these other-row valuations, since the four prime-power moduli exceed every difference between two of the eight rows. Let $R_t$ be the part of $n-t$ supported on primes at least eleven. Write $c_t=\max(0,1-|S_t|+\sum_{p\in S_t}e_p)$ at a lower corner. The inherited normalization is $u_p\ge(n/200)^{e_p}$. On an occupied row,

$$
R_t=\frac{\prod_{p\in S_t}u_p}{C_t(n-t)^{|S_t|-1}} \ \ge\ \frac{n^{c_t}}{C_t\,200^{\sum_{p\in S_t}e_p}}.
$$

If the expression inside the maximum defining $c_t$ is negative, the same bound follows from $R_t\ge1$. On an unoccupied row, $R_t=(n-t)/C_t\ge n/(2C_t)$ for $n\ge16$. Thus a log loss of $\lceil\log_2 C_t\rceil+{\bf1}_{S_t=\varnothing}+8\sum_{p\in S_t}e_p$ suffices for every row.

For a bad column, every prime power dividing an $R_t$ supplies a low label, since its prime divides $\binom n8$ and Kummer's test for $\binom nj$ has no carries at that prime. A polynomial with row minimum order $\mu_t$ then gives divisibility by $R_t^{\mu_t}$ across the rows, using their disjoint prime supports. For a rationally weighted product of columns, clear the weight denominators first. Its logarithmic loss is bounded by the weighted row losses plus the weighted coefficient bounds. Dividing by the unnormalized positive gap gives a sufficient bit cutoff, which must also exceed the largest nonvanishing cutoff among its columns. Explicit columns in this replay factor into coordinate shifts by $0,\ldots,7$, so their vanishing orders and nonvanishing at $9\le j\le n-j$ are checked directly. The recorded coefficient bounds and nonvanishing thresholds for the pencils remain hypotheses.

The first 24 further content jobs pass their endpoints at $2^{6957362}$, giving **62 retained edges**. Starting from the 902 record corners, these give 1,800 minimal corners. There are **1,615 exact positive gaps** and **185 open corners** in this replay. All 1,615 height joins pass, with largest sufficient cutoff $2^{349709}$ under the archived pencil bounds. This replay bypasses the 470 exploratory edges. The record frontier and pencil bounds still require independent verification for a complete certificate.

**Replay.** Run `python verification/octic-b12/content-certificate.py verification/octic-b23/record-pilot-shapes.json RECORD_PILOT.json 100000000 1000 TABLE.npz` and include `RECORD_PILOT.json` with the earlier content results in the endpoint replay. Then run `python verification/check-octic-72226-branches.py W14 RETAINED.json --record-frontier --output FRONTIER.json` and `python verification/check-octic-72226-joins.py W14 FRONTIER.json`.

**Conditional check of the remaining region.** Applying the full B11 edge list to the 185 open corners gives 2,280 minimal corners, with 1,468 positive gaps and 812 unresolved in the polynomial search. The largest joined cutoff is $2^{2615861}$ under the archived pencil bounds. This calculation assumes the full edge list, whose content audit is in progress. For each of the 1,176 older B11 residual corners, a corner in the new list is smaller or equal in every coordinate. The reverse fails at 162 new corners, for example $(.3932,.4721,.5884,.0478)$. Replays starting from the record frontier need these additional regions. To reproduce the check, use `python verification/check-octic-72226-branches.py W14 EDGES.json --open-corners-from FRONTIER.json --output CONDITIONAL.json` and run the height checker on `CONDITIONAL.json`.

#### Integer height bounds for the recorded symmetric jets

[B21](octic-polynomial-reach.md#b21-exact-columns-cover-134-residual-corners) provides 18 surjective symmetric jet matrices. Its estimated joins used floating-point determinant bounds. Here the checked ranks imply integer height bounds for the polynomial family. Choose a nonsingular maximal jet minor $A$ from symmetric monomials $v_j$ of residual degree at most $D$, and put $a=\det A$. For each $j$, lift the jets of $(X+Y)v_j$ through $A$ by Cramer's rule, then subtract the lift from $a(X+Y)v_j$. Include the analogous polynomial from lifting the constant $a$. All these polynomials have the required residual orders. A common zero with $X+Y=n>7$ would give a nonzero vector $(v_j)$ at that point, by the constant lift, and make $n$ an eigenvalue of multiplication by $X+Y$ on the jet space. Its eigenvalues are the row labels $0,\ldots,7$ by the degree filtration in each local algebra.

At a grid point $(x,y)$ with $M=\max(x,y)\ge1$, a residual jet of total order $k$ in degree at most $D+1$ has entry size at most $2\binom{D+1}{k}M^{D+1-k}$. Vandermonde's identity bounds the product of the two binomial factors, and a symmetric monomial has at most two terms. At the origin only coefficient terms survive. Use these bounds row by row in Hadamard's inequality, rounding each factor up to a power of two. Cramer's rule and multiplication by $X+Y$ need at most three extra bits beyond that determinant bound to bound a coefficient of the lifted family. The coordinate factors in B21 are positive and bounded by $n$ at the physical point, so they cost only degree. Apply the row losses above to each remaining corner.

Among the 185 open corners from the 62-edge replay, the B21 columns have seven positive gaps and three checked joins below $2^{6957362}$. The three lower corners in units of $10^{-4}$ are $(4987,2959,6233,248)$, $(5101,2261,7803,17)$ and $(5101,2261,7852,0)$. Their sufficient bit cutoffs are $3311682$, $5690172$ and $4547158$. Among the 812 conditional corners, the same test gives 90 positive gaps and 15 checked joins. These bounds reuse B21's recorded ranks and retain the respective frontier premises. Replay with `python verification/check-octic-72226-joins.py W14 FRONTIER.json --jet-columns verification/octic-b21/columns`.

On the 162 additional conditional corners, the B17 line-and-conic screen finds no obstruction, with least cover $1.0325$. The cone test with residual curve caps gives $v<1-10^{-6}$ at 89 of them. These are numerical screens using the [B17 domain and equations](octic-polynomial-reach.md#high-degree-columns-an-asymptotic-existence-test). Positive cone results still need an exact rank check and height join.

The next 24 completed content jobs raise the retained edge count to 86. Replaying only the 185 corners left by the record pilot gives 340 minimal corners, 78 positive gaps with their height joins checked, and 262 open corners. The largest of the 78 sufficient bit cutoffs is $1457092$. The B21 test gives three joins among the 262, leaving 259 open under these premises. To replay this batch, certify `verification/octic-b23/post-pilot-shapes.json` with the same $10^8$ range and B12 table, include its results in the endpoint replay, then use `--open-corners-from FRONTIER.json` with the record-pilot output as `FRONTIER.json`.

#### Bypassing the older square-centre record edges

The archive branches on 52 square-centre alternatives to obtain the 902 record corners from the preceding 674 corners in `weighted89_eight_postquad_frontier.json`. The branch replay reproduces those 902 corners exactly. Using 98 checked B23 edges directly on the 674 inherited corners gives 3,001 minimal corners, with 2,676 positive gaps. The largest sufficient bit cutoff is $1457092$ under the archived pencil bounds. The 325 unresolved corners are exactly the same set as on the 902-corner path. The B21 height test eliminates three, leaving 322 under the inherited frontier, finite cutoff and polynomial premises. The 52 earlier alternatives therefore need no analytic replay for this path.

Two still earlier archive frontiers, with 454 and 551 corners, were tested with the same 98 checked edges. They leave 14 and 18 lower corners outside the 325-corner union, respectively, and each covers every one of the 325 corners. The later inherited arithmetic still matters for this replay.

The next 12 content jobs bring the checked list to 110 edges. The replay from the same inherited 674 corners gives 3,442 finer corners. It has 3,076 positive gaps joined below $2^{6957362}$ under the archived pencil bounds. B21 gives three more height joins, leaving 363 open in this subdivision. The inherited frontier and the recorded pencil and jet inputs still govern these exclusions.

With 122 checked edges, the same starting frontier gives 3,864 corners, 3,439 positive gaps joined below $2^{6957362}$ under the archived pencil bounds, and three more B21 height joins. The largest polynomial cutoff is $2^{2414195}$, and 422 corners remain open in this subdivision.

With 134 checked edges, the same starting frontier gives 4,020 corners, 3,644 positive gaps joined below $2^{6957362}$ under the archived pencil bounds, and three more B21 height joins. The largest polynomial cutoff is $2^{1457092}$, and 373 corners remain open in this subdivision.

**Replay.** Certify the shapes in `verification/octic-b23/inherited-pilot-shapes.json` at the same $10^8$ range and include the results with the earlier batches. The first 12, 24 and 36 shapes give the 98-edge, 110-edge and 122-edge checkpoints. The full file gives 134 edges. Run `python verification/check-octic-72226-branches.py W14 RETAINED.json --inherited-frontier --output INHERITED.json`, then run the polynomial height checker on `INHERITED.json` with the recorded B21 columns.

To resume an interrupted content run, use `python verification/octic-b23/resume-content.py JOBS.json TABLE.npz WORKDIR` with the original priority jobs and directory of completed results. The script reuses completed matching certificates and writes each new completed batch atomically. Pass the resulting certificates to the endpoint checker before replaying the frontier.

#### A replay from the zero corner with regenerated pencils

The five continued CRT steps give $n\le2^{72953120}$ at $72226$, starting from the paper's finite bound as in [B20](octic-polynomial-reach.md#b20-the-finite-range-at-72226-extends-cheaply). At that cutoff the quota-reset batch gives 146 checked B23 edges. B22's 20 regenerated pencils also transfer to the $72226$ screen. The checker matches the archive filenames, digests, degrees and point or row requirements before using their certified coefficient bounds and nonvanishing cutoffs. The other eligible columns are 46 explicit products of coordinate shifts whose orders and nonvanishing are checked directly.

The [archived-clause checker](../verification/octic-b23/check-archive-clauses.py) gives 167 additional clauses for rows $(2,1,1,0)$. These comprise 95 pairwise, 32 coincident and 40 arithmetic-progression alternatives. On distinct rows it checks the row hypotheses and uses B22's content and endpoint checks. For a pair of primes on the same row it uses the product of their cofactors, which is at least $n-1$, with the exact slack in the two exponents. The input archives supply the Padé lemmas used in the endpoint replay.

From $(0,0,0,0)$ the 313 checked clauses give 6,138 minimal corners. Exact rational weights and the regenerated pencil bounds give 5,752 polynomial height joins. The largest sufficient cutoff is $2^{1465009}$. The recorded symmetric jets supply 20 further joins at $2^{72953120}$, leaving **366 unresolved corners**. This replay bypasses the inherited arithmetic frontier and uses regenerated bounds for every pencil it uses. Among the 366 unresolved lower corners, 74 already satisfy every B11 target vector, including the ones whose content checks are still running. These 74 need a new alternative or another polynomial column.

**Replay.** Certify `verification/octic-b23/quota-reset-shapes.json` with the same $10^8$ range and B12 table, and include it with the earlier results in the 146-edge endpoint replay at `--height-bits 72953120`. Run `python verification/octic-b23/check-archive-clauses.py W14 ARCHIVED.json` with the eight listed source certificates from the archive's `w14`. Concatenate the `edges` arrays in the two results. Run `python verification/check-octic-72226-branches.py W14 COMBINED.json --zero-frontier --certified-pencils verification/octic-b22 --output ZERO.json` and `python verification/check-octic-72226-joins.py W14 ZERO.json --certified-pencils verification/octic-b22 --jet-columns verification/octic-b21/columns --height-bits 72953120`.

#### Twenty-four more checked Padé clauses at $72226$

The next 24 completed content jobs give 170 B23 clauses at $2^{72953120}$. With the same 167 archive clauses, the zero-start replay leaves 7,988 minimal corners. There are 7,507 polynomial height joins with the regenerated pencils, with largest sufficient cutoff $2^{1465009}$. The recorded symmetric jets join 46 of the remaining 481 corners, leaving **435**.

Each of the 435 lower corners is coordinatewise at or above one of the previous 366. Of the prior 366, 199 remain and 167 lie outside the new region, so the union of unresolved boxes is strictly smaller. Of the 435 current lower corners, 210 already satisfy every B11 target vector and need a further inequality or a new column. Here a corner denotes the lower endpoint of the box in all four cofactor coordinates.

**Replay.** Certify [the 24 additional shapes](../verification/octic-b23/expanded-pilot-shapes.json) with `content-certificate.py` at `100000000 1000 TABLE.npz` and include the result in the preceding endpoint replay. The 337 clauses then feed the same zero-start branch, regenerated-pencil and recorded-jet checks.

#### A degree-747 column for the $72226$ residual

At $(.2787,.4306,.6529,.1414)$ take row orders $(212,166,163,186,149,124,106,93)$ and remove the coordinate factors $((X-s)(Y-s))^{a_s}$ with $(a_0,a_1,a_2,a_3)=(87,69,53,31)$. The residual symmetric jet map in degree 266 has **rank 17,955 modulo $2147483629$**, with 17,955 conditions and 17,956 monomials. Each row of the matrix extracts a Taylor coefficient at a point of the degree-seven triangular grid. Reflection identifies jets at interchanged points, and at a diagonal point it identifies the coefficients of the two interchanged derivative orders.

Full row rank gives the interpolation input to the [jet nonvanishing argument](octic-polynomial-reach.md#b18-checkpoint-an-exact-column-at-a-residual-corner). Lifting in degree 267 and restoring the coordinate factors gives column degree 747. The exact weighted row gain after subtracting that degree is $2659/10000$, and the Cramer and Hadamard bounds in the [height checker](../verification/check-octic-72226-joins.py) give cutoff $2^{36845781}$. The cutoff fits inside the proven finite range $2^{72953120}$. This single column joins **46 of the 435** open corners in the 337-clause replay. Their largest sufficient cutoff is $2^{70231485}$, and **389** remain.

**Replay.** Run `python verification/octic-b23/check-axis-jet.py verification/octic-b23/axis-jet-candidate.json COLUMN.json` with NumPy and python-flint. For the height test, pass `--jet-columns verification/octic-b21/columns --jet-columns verification/octic-b23/columns` to the join checker to apply the two sets in order. The [checked column](../verification/octic-b23/columns/2787-4306-6529-1414.json) stores the rank and factor data.

#### Direct cofactor targets at the expanded cutoff

Fix a checked square-centre shape. For a prime $p$ with stripping coefficient $b_p$, put $K_p=b_p\log p/w_p$, where $w_p=2$ on the centre row and $w_p=1$ on an outer row. At a prime attaining the stripping minimum $m$, its actual row exponent satisfies $w_p v_p(n-r_p)<b_p(m+1)$. Thus $n-r_p\ge n/2$ gives $\log u_p>\log n-K_p(m+1)-\log 2$. With the certified large-$m$ inequality $n^2>\kappa e^{Zm}$ this gives the slope $1-2K_p/Z$ and a loss bounded by $\max(K_p(1-\log\kappa/Z),0)+\log 2$. For $m\le M_0$, the same argument gives the slope one and loss $K_p(M_0+1)+\log 2$.

At the joined height $2^{72953120}$, round directly to the greatest checked multiple of $10^{-4}$ below both bounds. All 621 endpoint coordinates in the 170 B23 clauses increase, by one to six mesh units. The same 167 archive clauses and the new 170 give 7,928 minimal corners from zero, with 7,481 polynomial height joins. The B21 and degree-747 columns give 44 and 46 further joins, leaving **357** open lower corners. All are in the previous 389-corner region, and 380 of the previous lower corners lie outside the new region.

**Replay.** Add `--retarget` to the 170-edge content and endpoint replay. With the original content inputs, the retargeting retains the same shapes, rates and certified starts. Use the zero-start branch replay and check both sets of jet columns as above.

#### All 212 maximal B11 vectors certified

The final 71 priority content jobs bring the total to 241 checked B23 clauses, including representatives of **all 212 maximal target vectors** from the original B11 search. Of the 241, 105 start at the original $M_0$ and 136 use a raised start. Every retained endpoint passes at $2^{72953120}$. The 2,016 omitted B11 edges have target vectors covered by these maximal vectors.

With direct cofactor rounding and 167 archive clauses, the zero-start replay gives 12,652 minimal corners. There are 11,921 checked height joins using the regenerated polynomial pool, with largest sufficient cutoff $2^{14304558}$. The B21 and degree-747 columns join 55 and 45 further corners. **631 lower corners remain at $72226$.** Each is in the preceding unresolved region. In the 218-edge checkpoint immediately before the final two batches, 476 lower corners remained. Of those, 101 lie outside the final region. Subdividing the surviving boxes accounts for the higher count.

**Replay.** Certify [the final 71 shapes](../verification/octic-b23/final-priority-shapes.json) with `content-certificate.py` at `100000000 1000 TABLE.npz` and include the result with the preceding 170-edge inputs. Pass `--height-bits 72953120 --retarget --priority PRIORITY.json` to the endpoint checker. The priority file is empty. Follow with the same zero-start branch replay and the two successive jet checks. This closes the B23 content audit. The unresolved boxes still require further arithmetic alternatives or polynomial certificates.

#### Smaller jet heights in a Newton basis

Let $B_a(T)=\prod_{i<a}(T-s_i)$ with $s_i$ repeating $(0,7,2,5)$. Use the symmetrized products of $B_a(X)B_b(Y)$ as the jet basis. The basis change is integer unit triangular by total degree, so the existing symmetric jet ranks also apply in this basis. Every shifted factor has absolute value at most $n$ at the physical point $(j,n-j)$.

At a grid point $(x,y)$, the sum of absolute Taylor coefficients of $B_a(X)B_b(Y)$ is at most
\[
 \prod_{i<a}(1+|x-s_i|)\prod_{i<b}(1+|y-s_i|).
\]
For a symmetrized product add the bound with $a,b$ interchanged if $a\ne b$. Sum over the point representatives with positive orders to bound each jet column's Euclidean norm. The product of the largest $r$ column bounds, over the columns in degree $D+1$, bounds all required $r\times r$ minors. Here $r$ is the measured rank in degree $D$. The checker uses the sum of the corresponding integer upper bit bounds.

Multiplication by $X+Y$ has total coefficient weight at most $16$ on a symmetrized basis element, by $TB_a=B_{a+1}+s_aB_a$. If two terms combine on a diagonal product, the two adjacent shifts sum to at most nine. Apply Cramer's rule to the corresponding linear combination of jet columns. The numerator minors and the lifted term together cost at most five further bits. The remaining monomial-count and row-loss allowances are those in the ordinary height checker.

This gives 67 B21 joins and 52 degree-747 joins in the 408-clause replay. Thus **612 lower corners remain**, with 19 further joins from the height estimate alone. The degree-747 column's cutoff at its defining corner improves from $2^{36845781}$ to $2^{21900644}$.

**Replay.** Add `--newton-jet-height` to the two successive jet checks for the 408-clause replay.

#### Twelve higher content rates in the residual

The middle and tail margins from the content audit guided a search for larger uniform rates $G$ on existing shapes. Each of the 12 selected rates is certified from $m=20000$ using the same finite sieve, prime table and analytic tail checks. The endpoint checker tries these rates for the matching shapes while retaining the previous certificates. It verifies all 12 new alternatives at $2^{72953120}$.

The 420 verified clauses produce 12,458 minimal corners from zero. The regenerated polynomial pool joins 11,750. With the Newton height bound, the B21 and degree-747 columns join 67 and 51 further corners, leaving **590**. Each new lower corner is in the prior 612-corner region, and 347 of the prior lower corners lie outside the new region.

**Replay.** Certify [the 12 higher rates](../verification/octic-b23/higher-rate-72226-shapes.json) with `content-certificate.py` at `100000000 1000 TABLE.npz`. Add its output to the full 241-edge endpoint replay with `--retarget`, then use the zero-start branch replay and both jet checks with `--newton-jet-height`.

#### A second exact axis-factor column

At $(.4595,.3910,.6133,.0478)$ use row orders $(154,133,162,171,137,114,98,86)$ and paired coordinate factors with orders $(73,61,49,26)$ at shifts zero through three. The degree-269 symmetric residual jet matrix is square and has **rank $18,360$ modulo $2147483629$**. Lifting by one degree gives degree 688, with weighted gain $3721/10000$ at the defining corner. Its sufficient cutoff there is $2^{27467563}$ using the row height bound or $2^{16170148}$ using the Newton basis.

The new column supplies four additional joins in the 420-clause Newton-height replay. They occur at lower corners $(.4450,.3977,.5896,.0650)$, $(.4557,.3937,.6133,.0478)$, $(.4566,.3926,.6133,.0478)$ and $(.4729,.3905,.6233,.0238)$. The largest sufficient cutoff is $2^{60168963}$. **586 lower corners remain.**

**Replay.** Run `python verification/octic-b23/check-axis-jet.py verification/octic-b23/axis-jet-4595-candidate.json COLUMN.json`. The [checked column](../verification/octic-b23/columns/4595-3910-6133-478.json) is in the B23 column directory used by the height replay. The [cone scout](../verification/octic-b23/scout-axis-cone.py) and [integer scout](../verification/octic-b23/scout-axis-integer.py) use NumPy, SciPy and Clarabel to find candidate row orders using curve-load and trace constraints. The rank check verifies the chosen matrix separately.

#### Previously dominated shapes and block adjustment

All nine formerly omitted shapes certify at the proposed higher rates. Eight start at $m=20000$ and $(44,30,44)$ starts at $m=37700$. Their original and higher-rate alternatives bring the total to 438 clauses including the archive. From zero, there are 12,667 minimal corners, 11,855 regenerated-polynomial joins and 125 jet joins. The **687** remaining corners lie inside the prior 586-corner region, and 214 of the prior lower corners are excluded. The box volume in the unit exponent cube falls by $0.00028205\%$.

Among those 687 corners, compare each clause's targets with the least one-coordinate increases needed to join all of its branches using the recorded jets. The worst best-clause deficit is $.0392$, at $(.3891,.4304,.5896,.0650)$, and the median deficit is $.0103$. This test uses the recorded jet columns and their Newton heights. It determines the least mesh target by solving $H\,\mathrm{gain}>\mathrm{height\ allowance}$ in the varied coordinate. The centre-row capacity becomes linear once the two centre exponents sum to at least one.

The [explicit block-adjusted inequalities](octic-sharpened-pade.md#explicit-cutoffs-for-block-adjusted-clauses) give 685 further clauses at $2^{72953120}$. They strengthen the targets at 685 of the 687 lower corners, by up to $.0031$ in every coordinate of a selected seed. Applying them to the open region gives 2,115 refined lower corners. There are 27 regenerated-polynomial joins, four B21 jet joins and 59 joins from the two B23 polynomials. **2,025 lower corners remain.** Their boxes all lie in the previous region, whose unit-cube volume has fallen by $0.49108\%$. The worst best-clause deficit for the recorded jets is now $.0386$, at $(.3888,.4304,.5907,.0657)$. The median is $.0097$.

**Replay.** Certify [the nine shapes](../verification/octic-b23/stronger-omitted-shapes.json) with `content-certificate.py` at `100000000 1000 TABLE.npz` and add the output to the prior endpoint inputs with `--retarget`. After the zero-start branch replay, use `--newton-jet-height` and both jet directories, with `--open-output OPEN.json`. Run `python verification/octic-b23/check-adjusted-clauses.py RETAINED.json OPEN.json ADJUSTED.json`, where `RETAINED.json` is the output of the endpoint checker. Append the adjusted clauses to the 438 checked clauses and use `--open-corners-from OPEN.json` for the refinement. Replay the height joins with the same options. The [comparison checker](../verification/octic-b23/compare-frontiers.py) tests box containment and volume in the unit cube. The [branch-gap checker](../verification/octic-b23/check-jet-branch-gaps.py) measures the deficits for the recorded jets.

#### Positive-line obstructions in every degree at six profiles

At the hard corner $(.3888,.4304,.5907,.0657)$ and five other residual profiles, there is an exact obstruction to building a positive-gain column from lines with nonnegative normals and a surjective symmetric residual jet map. A line $aX+bY=c$ through a point of the triangular grid, with $a,b\ge0$, satisfies $c\le7(a+b)$ and stays positive at $j,n-j\ge9$. The numerical cone screen on 12 hard profiles found no gain from its 105 symmetric line orbits. The six [rational weight certificates](../verification/octic-b23/positive-line-obstructions.json) give an exact result for the specified profiles.

At each profile the symmetric nonnegative point weights $w_P$ sum to the row capacity on each row. Every allowed line has total point weight at most one. The checker enumerates all 203 supports containing at least two grid points, and each individual point also has weight at most one.

Let the residual orders be $R_P$ with $R_{(x,y)}=R_{(y,x)}$. For a surjective symmetric jet map in degree $D$, the number of jet conditions is at most $\dim V_D$ and is at least $\frac14\sum_P R_P^2$. The dimension formula gives $\dim V_D\le (D+2)^2/4$. Thus $\|R\|_2\le D+2$, and the rational norm bound gives $w\cdot R\le D+1$ for every $D$ beyond the indicated threshold. For the six certificates the thresholds are 78, 83, 89, 93, 99 and 93, respectively. Below each threshold the checker maximizes $w\cdot R$ exactly by dynamic programming over the symmetric point orbits and the jet dimension budget. An order $r$ costs $r(r+1)/2$ conditions off the diagonal and $\lfloor(r+1)^2/4\rfloor$ on it. Surjectivity requires $r\le D+1$.

For any proposed factor product of degree $d_F$ and resulting row orders $\mu_t$, weighting the covers gives $\sum_t\mu_t c_t\le d_F+w\cdot R\le d_F+D+1$. The last quantity is the degree allowance for the nonvanishing family lifted from symmetric jets. The resulting gain is at most zero in every degree for this construction.

**Replay.** Run `python verification/octic-b23/check-positive-line-obstructions.py`. The check uses integer arithmetic for the line weights, norm and finite degree budgets.

#### The archived conic factors satisfy the same six bounds

Recovering the exact equations and supports of the 5,896 archived nonsingular conics gives 3,953 with a positivity certificate on $X,Y\ge9$. The certificate writes the shifted conic as a nonnegative quadratic form on the nonnegative quadrant, plus linear terms with nonnegative coefficients and a strictly positive constant. For coefficients $(a,b,c)$ of the quadratic part, the check is $a,c\ge0$ and either $b\ge0$ or $b^2\le4ac$.

Each of the six point weight vectors charges at most $1.660239$ to any archived conic support, below its degree two. Each vector also charges less than two to the five heaviest points, so any nonsingular conic through at most five grid points satisfies the same bound. The previous all-degree obstruction therefore extends to columns using these conics together with the positive lines and a surjective symmetric residual jet map. The six residual boxes remain open.

**Replay.** Run `python verification/octic-b23/check-positive-conics.py` with python-flint. It reconstructs the integer coefficients, confirms nonsingularity and the full support, then checks the positivity and weight bounds. An exhaustive support check independent of the recorded conic list is the next calculation.

#### Exhaustive line and conic obstruction at six profiles

Enumerating the 376,992 five-point subsets of the triangular grid gives 154,723 distinct nonsingular conics through at least five grid points. The 5,896 supports of size at least six match the existing list exactly. A nonsingular conic through five distinct grid points spans the kernel of their evaluation matrix. A second independent quadratic through those points would share a component with the conic by Bézout, and hence be proportional. This proves completeness of the enumeration, including conics originally defined over an extension field.

All 294 line supports through at least two points satisfy the weight-one bound for each of the six vectors. The nonsingular conic supports satisfy the weight-two bound, using the five heaviest points for supports of size at most five. A singular conic factors into lines over an algebraic closure, and the same bound follows by adding the line bounds with multiplicity. Therefore the all-degree obstruction applies to arbitrary line and conic factors combined with a surjective symmetric residual jet map at these six profiles. Each profile still requires an exclusion.

**Replay.** Run `python verification/octic-b23/check-positive-conics.py --exhaustive` with NumPy and python-flint, then `python verification/octic-b23/check-positive-line-obstructions.py`.

#### Cubic factors satisfy the same six bounds

An irreducible plane cubic has order at most three in total on any line by Bézout. It has at most one double point, since a line through two double points would have total order at least four. A triple point would make the cubic homogeneous of degree three after translation to that point, and hence a product of lines over an algebraic closure.

The checker enumerates all multiplicity profiles on the grid that satisfy these restrictions and can exceed weight three for at least one certificate. It takes the pointwise maximum of the six weights to bound the unassigned rows. The enumeration processes the rows of the triangular grid in turn, with line-intersection counts maintained for the other lines. There are 2,994 multiplicity profiles above weight three for the pointwise maximum. Of these, 1,048 exceed weight three for an actual certificate.

For each of those 1,048 profiles, the evaluation matrix on the ten cubic monomials has full column rank. At the possible double point the matrix also imposes both first derivative conditions. Full rank modulo 1009 implies full rank in characteristic zero, so none of these profiles can lie on a cubic with the specified orders. Reducible cubics satisfy the bound by adding the line and conic bounds. This extends the all-degree symmetric-jet obstruction at the six profiles to factors of degrees one, two and three.

**Replay.** Run `python verification/octic-b23/check-cubic-factor-obstructions.py` with python-flint.

#### A quartic improves the Bézout cover at the hard corner

Fix the original point weights $w_P$ for $(.3888,.4304,.5907,.0657)$. A cover assigns nonnegative rational coefficients $a_C$ to curves so that $\sum_C a_C\operatorname{mult}_P(C)\ge w_P$ on the grid. Its cost is $\sum_C a_C\deg C$. For an irreducible curve $H$ distinct from every curve used, Bézout bounds $\sum_P w_P\operatorname{mult}_P(H)$ by the cost times $\deg H$. Curves used in the cover require their own weight checks.

The minimum cost using curves of degree at most three is exactly $2094983/2000000=1.0474915$. The cover that attains it uses lines and nonsingular conics. Its dual $y_P$ is the reflection average of an optimal line-and-conic dual, with denominator 32. For any proposed cover, $\sum_P w_Py_P$ is a lower bound if $\sum_P y_P\operatorname{mult}_P(C)\le\deg C$ for each allowed curve. The line and conic inequalities hold on the complete support lists, and the five largest dual weights total $27/16$. For cubics the calculation examines all 1,425,718 profiles on the positive-price points that meet the line bounds and exceed dual price three. Every corresponding evaluation and derivative matrix has rank ten over $\mathbb Q$. Orders at zero-price points can be discarded for this check. Reducible curves give the sum of their factors' inequalities.

The symmetric degree-four space has dimension nine. Among the eight-orbit evaluation sets whose dual price exceeds four, interpolation gives the quartic

$$
\begin{aligned}
Q(X,Y)={}&X^4+Y^4+2XY(X^2+Y^2)+3X^2Y^2\\
&-14(X^3+Y^3)-27XY(X+Y)+71(X^2+Y^2)\\
&+113XY-154(X+Y)+120.
\end{aligned}
$$

It meets 18 grid points, each with multiplicity one, and has dual charge $35/8$. The cubic bound forces $Q$ to be absolutely irreducible, since any proper factorization would have total charge at most four. The coefficients of $Q(9+X,9+Y)$ are nonnegative and its constant coefficient is positive, so $Q$ is positive on the physical quadrant $X,Y\ge9$. The original weights charge $Q$ only $3.420376$. Using $Q$ with lines and conics gives a cover of cost $3106433/3000000=1.035477\ldots$. Together with the weight bounds on the curves used, this gives a uniform bound of $1.035477\ldots\deg H$ at this profile. The target for a degree-only obstruction is $\deg H$.

#### The genus inequality bounds the remaining factor degrees

For any irreducible curve of degree $d$ over an algebraic closure, its multiplicities $m_P$ across the grid satisfy $\sum_P m_P(m_P-1)\le(d-1)(d-2)$. There are 36 grid points, so

$$
\sum_P(m_P-\tfrac12)^2\le d^2-3d+11,\qquad
\sum_P w_Pm_P\le \tfrac12\sum_P w_P+\|w\|_2\sqrt{d^2-3d+11}.
$$

For each of the six original weight vectors, $\|w\|_2<1$. To certify the bound $\sum_P w_Pm_P\le d$ for every $d\ge D$, check $2D\ge\sum_P w_P$ and check that $(2d-\sum_P w_P)^2-4\|w\|_2^2(d^2-3d+11)$ is nonnegative and has nonnegative forward difference at $D$. Its leading coefficient is positive, so both inequalities persist. The respective cutoffs are $104,110,118,123,130,123$. Combined with the factor bounds through degree three, this leaves degrees $4$ through $103$ at the hard profile and at most $4$ through $129$ across the six profiles. The genus inequality is classical. [Perrin, Chapter VI, Exercise 2(b)](https://www.math.ens.psl.eu/~obenoist/refs/Perrin.pdf#page=121)

**Replay.** From the root, run `python verification/octic-b23/check-bezout-cover.py` with python-flint. It verifies both rational covers on the 36-point grid, the degree-three dual bound, the quartic and the six genus cutoffs. The conic support inventory is the one established by the exhaustive B29 calculation.

#### The improved cover bounds every quartic at the hard corner

Write $b=3106433/3000000$ for the improved cover cost and $a_Q=144164/3000000$ for its quartic coefficient. For an irreducible quartic $H\ne Q$, define $M_Q=\sum_{P\in Q}\operatorname{mult}_P(H)$ over the 18 grid points on $Q$. Every used curve contributes a nonnegative Bézout deficit, so

$$
a_Q(16-M_Q)\le 4b-\sum_Pw_P\operatorname{mult}_P(H).
$$

A violation of the original weight bound makes the right side strictly less than $4(b-1)$. Since $4(b-1)<3a_Q$, it forces $M_Q\ge14$. The known quartic $Q$ already satisfies the original weight bound.

If $H$ is simple at every grid point it meets on $Q$, choose 14 such points. Of the 3,060 choices, 2,844 have evaluation rank 14 on the 15 quartic monomials, and the sole curve through them is $Q$. The other 216 choices have rank 13. A violating $H$ also passes through a point outside the support of $Q$, since the original weights of all 18 points total $3.420376$. Each of the 18 possible additional points imposes an independent equation because $Q$ is nonzero there. The resulting 2,055 distinct curves have full grid weight at most four, counting their actual multiplicities. Equality occurs for the union of the rows $X+Y=3,5,6,7$.

If $H$ has a multiple point on $Q$, truncate its orders on $Q$ to sum to 14 while retaining order at least two at one point. The genus bound allows up to three doubles or one triple. The possible multiplicity types after truncation are $(2,1^{12})$, $(2^2,1^{10})$, $(3,1^{11})$, and $(2^3,1^8)$. After discarding profiles with total multiplicity above four on a line, their counts are 47,628, 251,658, 3,294 and 519,450. Each interpolation kernel has dimension zero or one. Exact evaluation of the resulting curves, including all multiplicities outside $Q$, gives maximum weights $3.587684$, $3.552742$, no curve, and $2.928246$, respectively.

Reducible quartics inherit the sum of the lower-degree bounds. Hence the original point-weight inequality holds for every quartic at the hard profile, where the untested irreducible factor degrees are now $5$ through $103$. [Replay](../verification/octic-b23/check-quartic-intersections.py)

**Replay.** After the B31 checker, run `python verification/octic-b23/check-quartic-intersections.py` with python-flint. The search uses only the stored rational cover, the 18 simple points of $Q$ and exact interpolation.

#### Cover deficits and row restrictions bound quintics and sextics

Let $m_P$ be the grid multiplicities of an irreducible curve $H$ of degree $d\ge5$. Every curve $C$ in the improved cover is distinct from $H$. Write $I_C=\sum_{P\in C}m_P$, let $b$ be the cover cost, and put $\varepsilon_P=\sum_{C\ni P}a_C-w_P\ge0$. Every grid point on a cover curve is simple. The exact deficit identity is

$$
db-\sum_Pw_Pm_P=\sum_C a_C(d\deg C-I_C)+\sum_P\varepsilon_Pm_P.
$$

A violating profile has the right side strictly less than $d(b-1)$. Both sums consist of nonnegative terms. This couples all the cover intersections, including the 17 units on $Q$ required at $d=5$. The search enumerates the orders on one row $X+Y=t$ at a time. Each order is at most $d-1$, since an order-$d$ plane curve at a point factors into lines over an algebraic closure. Each row has total order at most $d$ by Bézout. The sum of the genus costs $\binom{m_P}{2}$ is at most $\binom{d-1}{2}$. For each unassigned row and remaining genus budget, a dynamic program bounds the greatest available weight and, separately, the greatest available intersection with each cover curve. The latter bounds give a lower bound on the deficit terms and permit exact pruning.

At $d=5$ this leaves 26,246 profiles above weight five. Each imposes at least 29 linear conditions on the 21 monomials of degree at most five, and each interpolation matrix has rank 21 modulo 1009.

There is a further restriction on the high-order rows. In coordinates $(t,X)=(X+Y,X)$, the coefficient of $X^{d-k}$ in $H$ is a polynomial in $t$ of degree at most $k$. A row with total order $d$ forces the leading coefficient to be nonzero. Divide through by it, so each row restriction is monic of degree $d$. Its first Newton sum varies affinely in $t$, and its second Newton sum varies quadratically. Two rows of order $d$ determine the affine function $S_1(t)$ from their known roots. A row of order $d-1$ has one remaining root $S_1(t)-\sum_{P\text{ on row }t}m_P X(P)$. Its square contributes to the second Newton sum. Thus all rows with orders $d-1$ or $d$ must give values on one quadratic after this correction. The implementation uses integer cross-multiplication. The weight vector is symmetric under interchange of $X$ and $Y$, so the search with Newton sums can take one profile from each reflection orbit.

With these row restrictions, no multiplicity profile survives in degree five or six. Thus the original weight inequality holds in both degrees at the hard profile. Reducible curves again inherit the sum of the factor bounds.

**Replay.** With Node and python-flint, run `python verification/octic-b23/check-cover-profiles.py 5` and the same command with `6`. Use `5 --cover-only` for the separate 26,246-profile interpolation result.

#### Subtracting line intersections lowers the genus cutoffs

Choose nonnegative rational coefficients $\alpha_L$ on grid lines, set $a=\sum_L\alpha_L$ and write $z_P=w_P-\sum_{L\ni P}\alpha_L$. For an irreducible curve of degree $d>1$, each line gives $\sum_{P\in L}m_P\le d$. Apply Cauchy–Schwarz to $z$ and the centred orders in the genus bound to obtain

$$
w\cdot m\le ad+\tfrac12\sum_P z_P+\|z\|_2\sqrt{d^2-3d+11}.
$$

The residual weights $z_P$ can have either sign. For each of the six profiles, 13 lines with rational coefficients give $1-a>\|z\|_2$ and a positive margin at the new cutoff $D$. Explicitly, $2(1-a)D\ge\sum_P z_P$ and the polynomial

$$
\left(2(1-a)d-\sum_Pz_P\right)^2-4\|z\|_2^2(d^2-3d+11)
$$

is positive with a nonnegative forward difference at $D$. Its leading coefficient is positive, which proves the bound for all $d\ge D$. This gives the six cutoffs $72,78,85,91,98,90$.

The integrality of $m_P$ handles one or two degrees just below these cutoffs. For a nonnegative genus multiplier $\beta$, price $\binom{m_P}{2}$ at $\beta$. The remaining contribution $z_Pm_P-\beta\binom{m_P}{2}$ is a sum of the first $m_P$ marginals in the list $z_P,z_P-\beta,\ldots,z_P-(d-2)\beta$. Every row has at most $d$ terms across its points, so the sum of its $d$ largest positive marginals bounds the contribution on that row. Adding $ad+\beta\binom{d-1}{2}$ gives an exact upper bound. The resulting cutoffs are $70,76,83,89,96,89$, compared with $104,110,118,123,130,123$ from genus alone.

**Replay.** Run `python verification/octic-b23/check-line-genus.py`. The rational certificates use the same 36 points and original weight vectors as the low-degree bounds.

### Exact one-coordinate targets at 72226

At the residual corner $(.4503,.4003,.6233,.0196)$, the row gains at rows $2,1,0$ are $.4503,.0236,.0196$. With the other gains fixed, the exact critical values for the full set of 90,933 archived columns are $16682/34375$ on row two, $8969/146000$ on row one and $46041/940000$ on row zero. A positive gap exists precisely when the varied gain exceeds its critical value. The positive witnesses use only columns in the earlier 43,862-column pool. Thus, to eliminate this box with a single disjunction and the present column pool, each prime in the disjunction must have a target at least as large as the corresponding entry below.

| Prime | First target on the $10^{-4}$ mesh | Increase over the residual corner |
| --- | ---: | ---: |
| 2 | $.4853$ | $.0350$ |
| 3 | $.4382$ | $.0379$ |
| 5 | $.6612$ | $.0379$ |
| 7 | $.0490$ | $.0294$ |

For each row, the retained nonnegative polynomial weights give zero gap at its critical gain and positive gap above it. The dual puts nonnegative weights on the 36 points. Its point-weighted cover is at most the degree of every eligible column. In each row, its weight sum is at least the gain at the given profile. Summing these inequalities bounds the gain of every nonnegative polynomial combination by its degree at the critical value and below. This verifies optimality within the selected pool in exact arithmetic and uses the archived column data and the stated nonvanishing metadata.

The strongest checked $28/27$ edge at the original corner falls short of the positive-polynomial targets by $.0378$ at two and $.0413$ at three. Among the 32 archived coefficient edges with the right prime partition, the closest falls short by $.0580$ at five. A floating-point scout over all 859 coprime coefficient choices $1\le a,b\le12$ with $\max(a,b)>1$ and $1\le aP-bQ\le12$, split smooth products $1<P,Q<10^7$, and shapes $2\le c\le32$, $1\le d<c$, $1\le e\le2c$ gives a best margin of about $-.09985$ before the finite endpoint losses. The table concerns a single disjunction; a chain of successive refinements can use different intermediate targets. [Rational primal and dual data](../verification/octic-72226/one-coordinate-certificates.json)

**Replay.** Run `python verification/check-octic-72226-thresholds.py PATH` with the same `w14` directory. The standard-library checker verifies the exact primal equality, each dual inequality and the archive digest. Run `python verification/check-octic-72226-coefficient-scout.py PATH` with NumPy for the two seed comparisons.

### Line-and-conic obstruction test at the hard corner

At $(.4503,.4003,.6233,.0196)$, auxiliary curves can furnish a bound for an irreducible polynomial outside their support by Bézout. Give each auxiliary curve a nonnegative weight and use its point multiplicities to induce weights on the 36 points. Require the total induced weight in each row to be at least that row's gain. A combination of weighted degree at most one, whose support curves themselves obey the proposed inequality, would prove the all-degree obstruction by factoring an arbitrary polynomial.

The numerical scout finds 294 line incidence patterns and 154,723 nonsingular conic incidence patterns through the 36 lattice points. The minimum weighted degree is approximately $1.10935$ using lines and $1.08049$ using lines and conics, when the induced weights must satisfy the degree inequality for every tested curve. Dropping those curve inequalities gives approximately $.93652$. The first search therefore gives no Bézout obstruction. The gap between the two optima leaves open a combination that checks only its actual support, as well as a certificate using higher-degree curves. The result is a numerical comparison of these programs.

**Replay.** Run `python verification/check-octic-72226-bezout-scout.py` with NumPy and SciPy. Conic discovery uses rounded minors, and the script checks the found null vectors directly on their defining points. [Scout](../verification/check-octic-72226-bezout-scout.py)

### Position patterns of the open classes

*Status: bounded computation from the published class list. 5 December 2026.* Chhoda leaves 127 classes open at index eight. For each, the row of $p\in\{2,3,5,7\}$ is $n\bmod p^k$ with $p^k=8,9,25,49$, and it lies in $0,\dots,7$. In 119 classes the four primes lie on four different rows. Eight classes have a shared row: $7400$, $23177$, $40376$, $49050$, $65025$, $67376$, $72226$ and $80802$. Only $67376$ and $72226$ have two primes on row one and the other two on rows zero and two, where $(n-1)^2-n(n-2)=1$ applies. The other six admit square identities with a row outside $\{0,1,2\}$ or with a constant larger than one, for example $(n-2)^2-n(n-4)=4$ for $23177$. The square-centre pipeline of this note therefore reaches at most eight classes. The 119 classes with distinct rows need a different alternative (queue item B13). [Pattern script](../verification/check-octic-class-patterns.py)

## The separate hard position pattern

Now suppose $(r_2,r_3,r_5,r_7)=(1,3,0,2)$, and $h=n-7$. The [known selected-overlap bound](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_8_carry_constraint.md) gives
$h^{367/10}\le10^{169000}E_7^{73}$ if $u_2,u_3,u_5\ge h^{3/10}$, using the actual overlap $E_7$ at seven. We regenerated its $1845\times1849$ symmetric jet matrix from Taylor coefficients and verified full row rank modulo $251$. The remaining exponent is $487-283-(7/10)(81+56+102)=367/10$. The coefficient norm bound is the one in the source.

There is a complementary calculation using $F$ without interpolation. Suppose $P_2\ge8,P_3\ge9,P_5\ge25,P_7\ge7$, where $P_p$ denotes the selected power. Direct valuation gives the rough parts for $t=0,\ldots,8$:

$$
\left(u_5/3,\ u_2,\ u_7,\ u_3/2,\ n-4,\ (n-5)/20,\ (n-6)/3,\ h/2,\ h-1\right).
$$

At each selected position $t=r_p$, set $L_p=\max_{0\le r\le t}\gcd(P_p,j-r)$. Since $L_p\mid n-t$, the complementary label also holds modulo $L_p$, giving the same row multiplicity for this smooth factor. Let $T_8$ be the product of the full rough components of $n-8$ whose low labels $j\bmod p^e\le8$ pass. For row $t$, a group index $a$ means $\min(r,t-r)=a$. Write $R_{6,0},R_{7,0},R_{7,1}$ for the corresponding rough groups on rows six and seven, and $T_{8,a}$ for the groups within $T_8$. The orders of $F$ on row eight are $5,4,3,2,2,2,3,4,5$. Put

$$
\mathcal A=R_{6,0}R_{7,0}^2R_{7,1}T_{8,0}^3T_{8,1}^2T_{8,2}.
$$

The listed factors are accounted for by the surplus orders above the row minima. Since $F(j,k)\le h^{30}$ for $n\le2h$, a bad octic column satisfies

$$
\boxed{(u_5L_5)^{10}(u_2L_2)^9(u_7L_7)^8(u_3L_3)^7T_8^2\mathcal A
\le C h^{12},\qquad C=3^{14}2^{10}20^5.}
\tag{2}
$$

Here the thick rows four through seven supply exponent $18$. If all four $u_p\ge h^{3/10}$, then $T_8^2\mathcal A\le C h^{9/5}$, in particular $T_8<h^{.91}$ and $(h-1)/T_8>h^{.08}$ for $h\ge10^{850}$. This bounds the passing mass on the ninth numerator row. With the three lower cofactor bounds of the known carry result, (2) also gives $(u_7L_7)^8T_8^2\mathcal A\le C h^{21/5}$. If in addition $T_8\ge h^{1/5}$, then $E_7\ge P_7/L_7\ge C^{-1/8}h^{21/40}$. For the first comparison, all levels between $L_7$ and $P_7$ are carries for the same column, since the low labels at $n-2$ are zero through two. This conditional exponent $21/40$ is stronger than $367/730$. Without a lower bound on $T_8$ or the surplus groups, (2) gives the weaker overlap exponent $19/40$.

The profile can also be saturated at the smooth primes by one actual column. Take

$$
j\bmod4\in\{2,3\},\quad j\bmod9\in\{4,5,7,8\},
\quad 5\nmid j,\quad j\bmod7\in\{3,4,5,6\}.
$$

These are $128$ classes modulo $1260$, closed under $j\mapsto n-j$ in the stated position pattern. They give a carry at every level through the selected powers at $3,5,7$, and at all levels from two through the selected exponent at two. Thus $E_3=P_3,E_5=P_5,E_7=P_7,E_2\ge P_2/2$, with $j\bmod P_7>2$. If $1260R_0R_1R_2\le\lfloor n/2\rfloor-8$, a CRT progression contains an admissible column in one of these classes and with label zero on every rough component of rows zero through two. This size condition holds for any actual row at $h\ge10^{60}$ for which $u_5,u_2,u_7\le h^{.31}$. It does not impose the remaining rough labels or higher digits. The control $n=399140625,j=3406$ has selected powers $16,2187,78125,49$, passes row zero with $R_0=1703$, and has column valuations $8,8,7,4$ in prime order $2,3,5,7$. It is a partial column control outside the target cofactor box.

The published [thirteen-line obstruction](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_8_curve_obstruction.md) can be made strict on non-row curves with positive weights at all $36$ points. In units of $1/10000$, keep the first four rows as in the source and use the last four rows

$$
\begin{gathered}
(1490,2000,3020,2000,1490),\\
(1600,1490,1910,1910,1490,1600),\\
(1000,1300,1120,3160,1120,1300,1000),\\
(1,1700,1600,1699,1699,1600,1700,1).
\end{gathered}
$$

Increase the coefficients of $X=2,Y=2$ to $520$ and $X=3,Y=3$ to $610$. The total is $9860/10000$, every non-row line in the cover has incidence strictly below one, and each point weight is covered. Bézout and factorization certify the strict non-row bounds. This leaves a relaxed profile with all label groups present and simultaneous saturation of the selected primes allowed by the separate CRT calculation.

## Reproduction and bounded exact rows

Run `python verification/check-eight-frontier.py PATH`, where `PATH` is the `w14/own` directory of Chhoda's [archive](https://zenodo.org/records/23217290). The scalar replay uses the retained frontier, edge, polynomial certificate, and $67376$ screen. Add `--pade --rank` with `python-flint` installed to repeat the directed comparison and modular rank. Both pass with python-flint 0.9.0 (5 December 2026). The files are read without executing the archived Python scripts.

Run `node verification/check-octic-columns.mjs 1000 7` for (2), its cover and column controls, and an exact scan of $h\in[10^7,10^{1000}]$ with all four cofactors in $[h^{.28},h^{.32}]$. Write $n=3P_5 R_0$. The bound $R_0\le h^{.32}/3<P_2$ makes $R_0$ the least positive inverse of $3P_5\bmod P_2$. The scan checks all $4{,}739{,}532$ exponent pairs within $P_2\le h_{\max}+6,\ P_5\le(h_{\max}+7)/3$. Of the $631{,}693$ exact two-power candidates, $47$ meet the necessary minimum power of three and none simultaneously meets the necessary minimum power of seven. A direct scan through $h=100{,}000$ supplies four two-power reconstruction controls before the other two primes are imposed. The bounded search leaves the high relaxed profile open.
