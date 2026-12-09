# Current research progress

**B33 and B34, 10 December 2026.** The cover deficit identity and the first two Newton sums on the rows prove the original point-weight inequality in degrees five and six at $(.3888,.4304,.5907,.0657)$. In degree five the cover alone gives a separate exact rank proof on 26,246 profiles. Subtracting weighted line intersections before applying genus and using the integer row bounds lowers the six high-degree cutoffs to $70,76,83,89,96,89$. The hard profile's remaining degrees are $7$ through $69$. The $72226\bmod88200$ class remains open. **Next action:** in B35, finish degree seven with the row moment and deficit search, then test pruning by the third Newton sum if needed. [Low degrees](octic-classes.md#cover-deficits-and-row-restrictions-bound-quintics-and-sextics) · [High degrees](octic-classes.md#subtracting-line-intersections-lowers-the-genus-cutoffs)

**10 December 2026 external sweep.** The latest located submissions and preprints give no change to the working frontier. [Sweep](external-status.md#10-december-2026)

**B32 done, 10 December 2026.** Any quartic exceeding the original weight four at $(.3888,.4304,.5907,.0657)$ would have to meet the new cover curve $Q$ with total grid multiplicity at least 14. Exact interpolation exhausts those profiles and proves the weight bound for every quartic. Factor degrees $5$ through $103$ remain at this profile, and the case $72226\bmod88200$ remains open. **Next action:** in B33, apply the same intersection deficit at degree five and compute the interpolation kernels after imposing the resulting 17 units on $Q$. [Quartic exclusion](octic-classes.md#the-improved-cover-bounds-every-quartic-at-the-hard-corner) · [Replay](../verification/octic-b23/check-quartic-intersections.py)

**B31 done, 10 December 2026.** The minimum Bézout-cover cost with curves of degree at most three is $1.0474915$ at $(.3888,.4304,.5907,.0657)$, by matching exact primal and dual certificates. A new absolutely irreducible quartic through 18 grid points lowers the cost to $1.035477\ldots$. The genus inequality proves the original weight bound for every irreducible factor of degree $\ge104$ at this profile and gives explicit cutoffs at all six profiles. [Covers and genus proof](octic-classes.md#a-quartic-improves-the-bézout-cover-at-the-hard-corner) · [Replay](../verification/octic-b23/check-bezout-cover.py)

**9 December 2026 external sweep.** The new Left to Solve reductions sharpen the cubic and far-range case splits. The at-most-two-prime cubic proof is an open submission and overlaps Plasma's earlier result. The five-index frontier is unchanged. Research resumes at B31 on the $72226\bmod88200$ class. [Sweep](external-status.md#9-december-2026) · [Phase 1](phase-1.md#left-to-solve-contributions)

**P2 done, 6 December 2026 (Claude): Chhoda's middle range $10\le i\le289$ is replayed for every $n$.** The remaining inputs are reported lemmas: Corollary S, Lemmas `lem:fat`, `lem:vdr`, `lem:interval` and `lem:crt`, BFT Theorem 2.1 and Proposition 6.1, and the archive's Padé lemma. The details are in the P2 list under B22 below. The consolidated replay README remains pending.

**B22 done, 5 December 2026 (Claude): $67376\bmod88200$ is closed at all heights, with every computation replayed.** The remaining inputs are reported lemmas. [Note](octic-classes.md#a-frontier-for-67376-without-the-record)

- **Endpoints of the 66 archived edges replayed.** `verification/octic-b22/check-archived-edges.py` rebuilds the constants of the archive's unequal-degree Padé lemma (`unbalanced_pade_audit.tex` and the coincident notes) in ball arithmetic. All 66 edges pass at $2^{1698583}$: least large-$m$ margin $.042$, least endpoint margin $132$. The recorded $Z$ values agree.
- **Reported proofs used:**
  - Chhoda's finite range;
  - Lemma alt and the general unequal-degree Padé lemma;
  - BFT Lemma 5.2;
  - Plasma's unequal-block and threshold lemmas;
  - the polynomial-column height argument.
- **20826 done, with every computation replayed.** 195 clauses from $(0,0,0,0)$ give 451 exact certificates, all inside Chhoda's range $2^{1698583}$. The clauses are archived pairwise, coincident and AP edges, the square-centre edges, the $7/6$ edge, and one new pairwise edge. All edge endpoints and contents are replayed. [Note](octic-classes.md#the-same-bypass-at-20826)
- **Earlier state of the 20826 bypass, now superseded:** `bypass-frontier.py W14 11131760 --search --20826` exchanges the rows of 2 and 3 in `check()`. It adds the 948 primals of `own/i8_cert20826_certificate.json`, the 20826 7/6 edge, and a new pairwise edge found by search: $49-3\cdot16=1$, shape $(24,14,14)$, targets $u_2>n^{.3737}$ or $u_7>n^{.1209}$ (`new-edges-20826.json`). It also adds both contents, which certify from $m=2000$ (`content-20826.log`).
  - One corner stays open: $(.3365,.1560,.8516,.1209)$. The LP over all columns gives gap $0$ there.
  - `scratchpad/search-pair.py CORNER` searches pairwise seeds and shapes for a clause cutting it. Archive clauses that cut it: an AP triple (2:.3966, 3:.7608, 7:.1530) and edge37 (2,7,.3733,.1203), whose certificate is missing.
  - `check-archived-edges.py W14 --20826` checks the 20826 clause list once it exists.
- **Next action (Claude):** P2, promoted after the queue review.
  - **Inventory, first pass.** The archive's `w13/` (20 MB, 187 files; extracted with `paper/` to `%TEMP%/erdos699-b22/full`) holds the middle-range material: `middle_range.tex`, `finite_audit*.{tex,json,py}`, `prime_gap_*`, the `bft_*` certificates with their `check_bft_*.py`, `middle_*`, `small_middle_*` and `vdr_tail_certificate.json`. The paper's §7 (`paper/paper699.tex`, lines 579–650) and Table `tab:joins` give the groups.
  - **Cheapest self-contained block: $121\le i\le289$.** It needs no Padé input: a sieve for $n<10^9$ (10,572,377 row checks by Corollary S with exact $U_i(n)$, or a prime in $(n-i,n]$), then interval bisection with the discriminant criterion from $10^9$ (14,363 nodes, Lemma `lem:interval`). The candidate files are `finite_audit_121_1e9.json` and `prime_gap_121_1e9.json`.
  - **Next block:** $29$ and $35\le i\le120$, the same with the fat-line criterion from $10^7$.
  - **Done: $121\le i\le289$, $n<10^9$.** `verification/p2/check-middle-121-low.py` sieves the primes below $10^9+290$. For every $n=p+d$ in a prime gap with $d\ge i$, it tests Corollary S with the exact $U_i(n)$ from Kummer's carries, with an exact-integer fallback near equality. It finds 641,305 rows and 10,572,377 checks with no failure, exactly the archive's counts (`prime_gap_121_1e9.json`), in 5 minutes. *Replayed computation.* Log: `verification/p2/check-middle-121-low.log`.
  - **Done: $121\le i\le289$, $n\ge10^9$.** `verification/p2/check-middle-121-high.py` bisects $[10^9,2^{t_i}]$ with the envelope $E_p(L,H)$ of Lemma `lem:interval` in `eq:disccrit`, the left side at $H$ and the right at $L$, in double precision with a $10^{-4}$ margin and 256-bit arb balls below it. Above $2^{t_i}$ it uses only $U_i(n)\le n^{s_i}$ (from $p^{v_p\binom ni}\le n$), so $\log R$ is increasing beyond $N_0=2iA/B$, with $A=\tfrac32i(i-1)-(2i-2)s_i$ and $B=\tfrac12i(i-1)-(2i-2)s_i>0$. One ball check at $T=2^{t_i}>N_0$ closes the tail. It needs 26,837 nodes in all, against the archive's 14,363, because it drops the paper's divisor $D_i$ and starts the tail later (at $2^{522}$ for $i=121$, where $B$ is smallest). It runs in 6 seconds with no failure. *Replayed computation.* Log: `verification/p2/check-middle-121-high.log`.
  - **Block $121\le i\le289$ closed by replay:** every $n$ and every $121\le i\le289$, given the paper's Corollary S, `eq:disccrit` and Lemma `lem:interval` (reported lemmas).
  - **Done: $i=29$ and $35\le i\le120$.** The low-range script now takes an index set (`check-middle-121-low.py 10000000 29,35-120`). It finds 982,566 rows and 8,399,756 checks with no failure. Since $i=29$ lies in every row, the checks for $35\le i\le120$ number $8{,}399{,}756-982{,}566=7{,}417{,}190$, the paper's count. `verification/p2/check-middle-fat-high.py` bisects from $10^7$ with the fat-line criterion `eq:fatcrit` (Lemma `lem:vdr`) and the envelope. Above a power of two it uses $U\le n^{s_i}$; the exponent $\mu(i-s_i)-d$ is positive for every index in the group, ranging from 10 at $i=29$ to 1170 at $i=120$. It needs 2,297,981 nodes (paper: 2,227,170 and 41,249) in 75 seconds, with no failure. *Replayed computation.* Logs: `check-middle-35-low.log`, `check-middle-fat-high.log`.
  - **Started: $i=17,23$ and $26\le i\le34$.** Below $10^7$: `check-middle-121-low.py 10000000 17,23,26-34` leaves only $(2200,17)$, as in the paper. Its 12,643,539 checks differ from the paper's 26,004,425; the cause is not yet known, but the surviving set agrees. `verification/p2/check-2200-17.py` tests every $17<j\le1100$ with exact binomials: each $j$ shares a prime $\ge17$ with $\binom{2200}{17}$. *Replayed computation.* Logs: `check-middle-17-low.log`, `check-2200-17.log`.
  - **Done: $i=17,23,26\le i\le34$, $n\ge10^7$.** `verification/p2/check-middle-bft-high.py` regenerates the minimal vectors of the 14 BFT pair clauses from all $2^{14}$ choices: 673 distinct, 31 minimal, least sum $913/1000$, matching the archive's `middle_bft_vectors.json`. On each interval the $p$-part of $U$ is capped by $\min\{E_p,\log_pQ_p,\log_p(H/(L-i+1)^{v_p})\}$, and the interval is excluded only if `eq:fatcrit` fails for all 31 vectors. The tail uses $U\le n^{s_i}(n-i+1)^{-0.913}$, which is monotone because $\mu(i-s_i+0.913)>d$ (from 4.52 at $i=17$ to 36.5 at $i=29$). It needs 1,506,915 nodes (paper: 1,303,851) in 214 seconds, with no failure. *Replayed computation*, on a reported lemma. Log: `check-middle-bft-high.log`.
  - **BFT Theorem 2.1 checked against the primary source** (author-hosted PDF, `people.math.sc.edu/filaseta/papers/BFTpaper0207.pdf`, page 4, text extracted with pypdf on 5 December 2026). All 14 values of $\lambda(p,q)$ agree with the archive's table. The hypothesis is $|p^kx_1-q^lx_2|\le100$ with nonnegative $k,l,x_1,x_2$, so $x=y$ is allowed and $p^k$ need not be the full power. The exceptions are $p^kx_1\le1000$ or a pair from a finite list whose entries are at most 1,771,561; neither occurs for rows above $2\cdot10^6$.
  - **P2 status.** Replayed for every $n$: $17$, $23$, $26\le i\le289$. Left: $10\le i\le16$, $18\le i\le22$, $24$, $25$. They need the Padé alternatives, BFT Proposition 6.1, the forms of Table `tab:forms` and the CRT enumeration of Lemma `lem:crt` to $10^{100}$.
  - **Done: middle ranges by BFT Proposition 6.1** (checked against the PDF, page 21). For $10^4<p^kx_1<e^{10^6}$, $|p^kx_1-q^lx_2|\le100$ and $2\le p<q\le13$, it gives $\max(x_1,x_2)>\min^{1/3}$ outside 93 pairs, all with $p^kx_1\le2{,}693{,}359{,}375<2^{32}$. So for $2^{32}<n\le2^{10^6}$ every pair of the $t$ primes $\le13$ below $i$ gives a clause, and $U_i(n)\le n^{s_i}(n-i+1)^{-(t-1)/3}$. `verification/p2/check-middle-prop61.py` puts this into `eq:fatcrit`, which is monotone when $\mu(i-s_i+(t-1)/3)>d$. The criterion holds from $2^{b_i}$, with $b_i=56,909,80,1257,95,56,127,73,161,90,197,109$ for $i=11,12,13,14,15,16,18,19,21,22,24,25$. Each start is at most the top of the paper's enumeration range ($10^{100}>2^{332}$, or $2^{1310}$, $2^{1468}$ for $i=12,14$), and below the paper's own middle-range starts except at $i=24$. Not covered: $i=10$ (exponent $0$) and $i=20$ (exponent $1/3$, from $2^{3119}$ only), which use the forms and a $(17,19)$ alternative. *Replayed computation*, on a reported lemma. Log: `check-middle-prop61.log`.
  - **Done: below $10^7$ for $10\le i\le25$, $i\ne17,23$.** The sieve (`check-middle-121-low.py 10000000 10-16,18-22,24,25`, log `check-middle-10-low.log`) leaves eight rows: $(126,i)$ and $(330,i)$ for $i=11,12,13$, $(630,11)$ and $(2200,14)$. `check-2200-17.py` checks every $j$ for each of them, and none has a bad $j$.
  - **Done: $[10^7,2^{b_i}]$ by the enumeration of Lemma `lem:crt`.** `verification/p2/check-middle-crt.py I TOP` enumerates the prime pairs $p\ne q<i$, the powers $B\le A$, the offset differences and the CRT classes. It keeps the $n\in[10^7,2^{TOP}]$ with $n\ge A$ and $i^i(AB)^{2s_i}\ge[2(n-1)]^i$ (relative slack $10^{-9}$). Each candidate is then excluded by Corollary S with the exact $U_i(n)$ or by a proven prime in $(n-i,n]$ (python-flint). As a sanity check, from $n\ge30$ it finds exactly the sieve's survivors (126, 330, 630 for $i=11$; 2200 for $i=14,17$). There are no survivors for $i=11,13,15,16,18,19,21,22,24,25$ up to their $2^{b_i}$, nor for $i=10,12,20$ up to $2^{404},2^{909},2^{400}$. Log: `check-middle-crt.log`.
  - **Done: the tails $n\ge2^{10^6}$ from the archive's 41 Padé alternatives** (`w14/i14_graph_certificate.json`, copied to `verification/p2/tail-edges.json`).
    - The 41 content premises are recertified from $m=2000$ by `verification/octic-b12/content-certificate.py` (`tail-content.log`, 2 minutes).
    - `verification/p2/check-tail-edges.py` recomputes the constants with the B22 helpers. It uses the exact row loss $\log(n/X)<2^{-999990}$ in place of B22's $\log2$; with $\log2$, edge 0 misses by $0.04$. All 41 endpoint inequalities pass, with least margin $0.297$, and $Z$ agrees with the archive's values exactly.
    - Each edge is recorded in the orientation of its seed, and some have $P$ a power of $q$.
    - The exact graph minimum on $\{2,\dots,13\}$ is $1.46$ (on $\{2,3,5,7\}$: $0.8029$; on $\{2,\dots,11\}$: $1.2358$).
    - The fat-line tail then closes $i=11,13,15,16,18,19,21,22,24,25$. It does not close $10,12,14,20$ (exponents $-1.77,-0.93,-2.56,-3.80$).
    - The archive's note `w14/literature_general_graph.tex` states that the lemma allows equal rows and either ordering.
  - **Closed for every $n$ by replay: $11,13,15,16,18,19,21,22,24,25$.** Each rests on the low sieve, the enumeration, Proposition 6.1 and the Padé tail. *Replayed computation*, on reported lemmas: Corollary S, Lemma `lem:vdr`, BFT Proposition 6.1, and the archive's Padé lemma.
  - **Done: the 46 relaxed-graph alternatives** (`w14/relaxed_graph_certificate.json`, copied to `tail-edges-46.json`).
    - Their 43 content premises are recertified (`tail-content-46.log`). The shape $(29,13,14)$, with $M_0=1950$, is certified at $T=975$ so that $m\ge2T$ (`tail-content-1950.log`).
    - With all 87 edges, `check-tail-edges.py` gives graph minima $1.02$ on $\{2,3,5,7\}$, $1.363$ on $\{2,\dots,11\}$, $1.46$ on $\{2,\dots,13\}$, $1.5646$ with $17$, and $1.80$ with $17,19$ (the archive uses $1.67$ for $i=20$).
    - The tails close for every index except $14$.
  - **Done: $i=10$, middle range $[2^{404},2^{10^6}]$** (`check-middle-i10-band.py`, data `i10-forms.json`). The data are the archive's forms $F=L\,A(u,v)$, $G=L\,B(u,v)$; no archive code is used. The script checks:
    - order $\ge16$ at all 55 points;
    - $\operatorname{Res}_v(A,B)$ of degree 144, with no root $u\le-1$;
    - $H<2^{79}$;
    - $(n-9)^{176}4^{27}>H(10!)^{16}n^{175}$ from $2^{404}$, using $U\le n^4/(n-9)$ from Proposition 6.1.
  - **Done: $i=14$, tail $n\ge2^{10^6}$** (`check-tail-i14.py`, data `i14-forms.json`, 4.7 MB). It uses the degree-662, order-70 forms:
    - The order is checked at one point per $S_3$-orbit (21 orbits): Taylor-shift in $(u,v)$, then series along $70-\operatorname{ord}_L$ directions. A perturbed coefficient is caught.
    - The resultant is nonzero by the mod-65521 specialization at $u=-1$, and the Sylvester root bound is $2^{368324}<n^2/2$.
    - With the graph saving $1.46$, the fat-point inequality fails by $1.3\cdot10^5$ nats at $2^{10^6}$ and stays failed beyond.
  - **Closed for every $n$ by replay: $10,11,12,13,15,16,18,19,21,22,24,25$** (with $17,23,26\le i\le289$ above). All rest on reported lemmas: Corollary S, Lemmas `lem:fat`/`lem:vdr`, BFT Theorem 2.1 and Proposition 6.1, and the archive's Padé lemma.
  - **Done: $i=14$ and $i=20$, by the enumeration with the discriminant stage.**
    - `check-middle-crt.py 14 1257` (log `check-middle-crt-14.log`, 10 minutes): 78,041,559 CRT solutions and 43,453 candidates, all excluded by Corollary S. No survivors.
    - `check-middle-crt.py 20 3119` (log `check-middle-crt-20.log`, 4.9 hours): 974,224,915 solutions and 37,999 candidates, all excluded by Corollary S. No survivors.
    - The candidate counts equal those of the runs to $2^{120}$ ($i=14$) and $2^{400}$ ($i=20$), so no candidate lies above those heights.
    - For $i=20$ this replaces the paper's $(17,19)$ alternative: Proposition 6.1 covers $[2^{3119},2^{10^6}]$, and the 87-edge graph (minimum $1.80$) covers the tail.
  - **P2 done: every $10\le i\le289$ is closed for every $n$ by replay**, on the reported lemmas listed at the top. The count differences from the paper (bisection nodes, and the checks of the $i=17$ group) are recorded above; none changes a conclusion. *Replayed computation*, not an algebraic proof of the lemmas.
  - Branch-and-close (start from $(0,0,0,0)$, use certified clauses, close exactly with stored primals, search seeds and shapes for missing clauses) is recorded for Codex at $72226$.
  - At the distinct-row classes, the shortfall is in clause strength, not frontier bookkeeping (B13, B16, B19).

**B22 second session, 5 December 2026 (Claude): at 67376 the record frontier is bypassed.**

- **Result.** From the corner $(0,0,0,0)$, 162 clauses close every corner of the rows $(0,2,1,1)$, using the screen's stored primal solutions. There are 590 exact certificates, with least gap $4.6\cdot10^{-6}$. Every threshold and cutoff is at most 718,507 bits, below Chhoda's $2^{1698583}$. *Replayed certificates.* [Note](octic-classes.md#a-frontier-for-67376-without-the-record)
- **Clauses.** 2 pair alternatives (B22), 94 square-centre edges (B9 and B12; all pass at $2^{4348354}$), 48 archived pairwise edges and 18 archived coincident edges.
- **Not needed.** The record frontier, whose base certificates are missing from the archive, and the B5 branch certificates.
- **Then a reported input, since replayed (above):** the endpoint inequalities of the 66 archived edges. Their contents are certified (`record-content.log`).
- **Record stages replayed.** For these rows, the record's 948 corners are reproduced exactly from the archived middle-prime-5 base and the archived clauses of the later stages. Only the base lacks certificates.

**B22 first session done, 5 December 2026 (Claude): at 67376 the pencils and pair alternatives are replayed; only the record frontier remained.**

- **Pencils.** *Replayed certificates.*
  - All 20 interpolation systems are solved exactly. Their nullities range from 2 to 15.
  - After saturating the kernel lattice and LLL, two vectors with a line-only gcd give a resultant cutoff, and their point multiplicities are rechecked exactly.
  - The 19 regenerated pencils have heights of 138–1,524 bits, 14 of them below the recorded height, and cutoffs at most $2^{386751}$.
  - The degree-155 pencil is checked from its archived kernel: 15,340 bits and cutoff $2^{4725266}$. Its regeneration is still running.
  - Files: `verification/octic-b22/certify-pencils.py` and `certified-pencils.json`.
- **Pair alternatives.** *Reported lemma, replayed computation.*
  - Plasma's $(.01,.57)$, $(.02,.56)$ and $(.05,.52)$ had unevaluated thresholds.
  - Plasma's own explicit-constant code shows that the $(.01,.57)$ rate sits $10^{-4}$ below the prime sum. Its gcd bootstrap stalls at $m_0\approx2.5\cdot10^{10}$, and even an ideal start needs $5.6\cdot10^6$ bits.
  - The B5 LP needs only $u>h^{.02}$ or $v>h^{.54}$, and $u>h^{.03}$ or $v>h^{.51}$, with $h=n-2$.
  - New Padé directions $(10,9,34)$ and $(7,6,21)$, at 95% and 90% of the prime-sum rate, prove these for $h\ge2^{132004}$ and $2^{84530}$. The gcd bootstrap reaches $m_0=1000$. Files: `pair-thresholds.py` and `pair-thresholds.json`.
- **B5 again.** The 174 branch certificates (`branch-certificates.json`) have least gap $.000644$.
- **Range.** One CRT step gives ES(8) at $67376$ for $n\le2^{6957356}$. A second step is running (`bootstrap-67376-continued.log`).
- **Check.** `check-octic-67376.py W14/own certified-pencils.json branch-certificates.json 6957356` passes. The B8 thresholds are at most 111,933 bits, and every cutoff is at most $2^{4725266}$.
- So $67376\bmod88200$ is closed at all heights, conditional only on the record frontier. It also uses the reported proofs: Chhoda's finite range and Lemma alt, BFT Lemma 5.2, and Plasma's unequal-block and numerical-threshold lemmas. [Note](octic-classes.md#pencils-and-pair-alternatives-for-67376)
- **Record frontier, first inventory.** `verification/octic-b22/record-chain.py W14 OUT.json` follows the dependency digests from `weighted89_eight_squarecenter_certified_frontier.json`, the record. The full `w14` is extracted to `%TEMP%/erdos699-b22/full/w14`, in 8 seconds with `tar --force-local`.
  - The chain has 873 files. 302 are in the archive and 571 are not, mostly earlier `w13` and `attempts/` files. Every digest of a file that is present matches.
  - The record itself is flagged `analytic_extension_not_independently_audited`.
  - 23 edge files hold 3,304 edges. 1,447 of them have no content fields: 1,360 unbalanced edges and the analytic graph audits.
  - The others rest on 474 distinct content premises $(\text{shape},G,M_0)$. Most cite archived content certificates (`relaxed_graph_certificate.json`, `i14_graph_certificate.json`, `small_middle_product_content_*.json`), which have exact covers to $10^6$ plus an analytic part. But 275 edges name no source, and 12 cite files missing from the archive.
  - Output: `record-chain.json`.
- **Content premises of the chain, done.** All 474 premises certify from their recorded $M_0$ (`record-content.log`); 252 are trivial. B12's definition matches the archived content values block for block in both families, Lemma alt and AP triples. *Replayed certificates.*
- **Pencil 16 regenerated.** Height 15,340 bits, as archived, so all 20 pencils are regenerated. A second CRT step gives ES(8) at $67376$ to $2^{11131760}$.
- **72226.** Five CRT steps give ES(8) to $2^{72953120}$, and 77 of the 134 B21 corners have cutoffs inside (`verification/octic-b21/cutoffs-72953120.log`).
- Superseded by the second session above.

**Q4 done, 5 December 2026.** [Proposition 10](cubic-quotients.md#excluding-every-rational-balanced-sextic) excludes every rational degree-six polynomial family with row-one degrees $(3,3)$ and row-two degrees $(2,2,2)$. Newton sums fix the column shift at $1/2$. The two Bézout quotients must be quadratic, and the outer-label quartic forces their difference to be linear. Comparing it with the middle quadratic then forces centred reflection and the nonsquare discriminant $52$. This is an algebraic proof for that polynomial profile. The index-three problem remains open.

**B23 checkpoint (Codex), 5 December 2026.** At $72226$, 146 B23 edges and 167 independently checked archived clauses give a replay from the zero corner. The 20 regenerated B22 pencils and 46 verified explicit products give 5,752 checked polynomial height joins at $2^{72953120}$. B21 ranks give 20 additional joins, leaving 366 open corners. The inherited frontier is bypassed. **Next:** finish the remaining maximal-vector content jobs, apply them to the zero-start region, and target the 74 open corners that already satisfy every B11 candidate vector. Claude owns P2. [Results and replay](octic-classes.md#a-replay-from-the-zero-corner-with-regenerated-pencils) · [Coordination](coordination/README.md)

**B23 follow-up (Codex), 5 December 2026.** At $72226$, 24 further content checks bring the total to 337 clauses including the archive. From zero, 7,507 polynomial height joins and 46 recorded jet joins leave 435 corners at $2^{72953120}$. All lie in the previous unresolved region, and 167 of the previous lower corners are excluded. **Next:** finish the pending maximal-vector jobs and check the symmetric jet rank of the degree-747 axis-factor prospect at $(.2787,.4306,.6529,.1414)$. Its gain is $.2659$, with $2^{36845781}$ a prospective cutoff if the jet map is onto. [Results and replay](octic-classes.md#twenty-four-more-checked-padé-clauses-at-72226)

**B23 polynomial checkpoint (Codex), 5 December 2026.** The degree-747 prospect has exact symmetric jet rank $17955/17955$ modulo $2147483629$. Its proven cutoff is $2^{36845781}$. At $2^{72953120}$ the new column closes 46 of the 435 open corners in the 337-clause replay, leaving 389. **Next:** round the cofactor endpoints directly at the expanded finite cutoff and replay the resulting stronger clauses together with this column. The remaining priority content jobs continue. [Results and replay](octic-classes.md#a-degree-747-column-for-the-72226-residual)

**B23 endpoint checkpoint (Codex), 5 December 2026.** Direct cofactor bounds at $2^{72953120}$ strengthen all 621 endpoints of the 170 checked B23 clauses, using their existing content certificates. The 337 clauses and both sets of jet columns leave 357 lower corners, all in the preceding 389-corner region. **Next:** apply the same check to the remaining priority content results, then test the resulting residual against the strengthened directed envelope. [Proof and replay](octic-classes.md#direct-cofactor-targets-at-the-expanded-cutoff)

**B23 done (Codex), 5 December 2026.** The 241 checked B23 clauses cover all 212 maximal B11 target vectors. With direct cofactor rounding, 167 archive clauses and both jet checks, the zero-start replay leaves 631 lower corners at $2^{72953120}$. **Next (B24):** verify the symmetric jet rank at $(.4595,.3910,.6133,.0478)$ and measure the height joins in the 631-corner residual. Claude owns P2. [Results and replay](octic-classes.md#all-212-maximal-b11-vectors-certified)

**B24 height checkpoint (Codex), 5 December 2026.** A Newton basis with shifts $(0,7,2,5)$ improves the exact determinant height estimate. Reusing the existing ranks gives 19 further height joins and leaves 612 lower corners in the 408-clause replay. **Next:** check the rank at $(.4595,.3910,.6133,.0478)$ and apply the higher-rate Padé pilot to this baseline. [Proof and replay](octic-classes.md#smaller-jet-heights-in-a-newton-basis)

**B24 content checkpoint (Codex), 5 December 2026.** All 12 higher-rate shapes certify from $m=20000$ and pass their endpoints at $2^{72953120}$. The 420-clause replay with Newton heights leaves 590 corners, all inside the previous residual region. **Next:** finish the exact rank at $(.4595,.3910,.6133,.0478)$ and check its height cutoffs in the 590-corner replay. [Results and replay](octic-classes.md#twelve-higher-content-rates-in-the-residual)

**B24 done (Codex), 5 December 2026.** The second column has degree 688 and exact rank $18360/18360$. The Newton height cutoff at its defining corner is $2^{16170148}$. It joins four more boxes, leaving 586. **Next (B25):** certify the nine newly useful shapes from the original dominated pool and replay their alternatives. Claude owns P2. [Results and replay](octic-classes.md#a-second-exact-axis-factor-column)

**B25 and B26 done (Codex), 5 December 2026.** The nine formerly omitted shapes certify at their higher rates. The resulting 438-clause replay leaves 687 lower corners. A further 685 block-adjusted clauses exclude 685 of those lower corners. The new subdivision has 2,025 open corners and a box-volume reduction of $0.49108\%$ in the unit exponent cube. The worst one-step deficit for the recorded jets is $.0386$. The exact asymptotic coefficient-content rate rules out three leading shapes of $225-2\cdot112=1$ via $\Omega<0$. **Next (B27):** compare the axis-only and positive-line-factor cone at the worst current profile $(.3888,.4304,.5907,.0657)$ and the nearby hard profiles, then test a new exact rank where the larger factor pool improves the prospect. [Residual replay](octic-classes.md#previously-dominated-shapes-and-block-adjustment) · [Content ceiling](octic-sharpened-pade.md#the-coefficient-content-ceiling-at-a-fixed-shape)

**B27 done (Codex), 5 December 2026.** Six exact rational weight certificates obstruct every degree of the positive-line-factor and surjective symmetric jet construction, including the hardest recorded profile $(.3888,.4304,.5907,.0657)$. The proof uses all 203 positive line supports, a norm bound at high degree and an exact finite check below it. **Next (B28):** test nonsingular conics through at least six grid points whose leading form and shifted coefficients prove positivity at $j,n-j\ge9$. Determine which such conics violate the six price bounds. [Proof and replay](octic-classes.md#positive-line-obstructions-in-every-degree-at-six-profiles)

**B28 done (Codex), 5 December 2026.** Exactly reconstructed all 5,896 archived conics, of which 3,953 pass the positivity test. All six weight witnesses satisfy the degree-two bound for every archived support and for any support of size at most five. **Next (B29):** enumerate the five-point systems exactly and compare all recovered nonsingular conics through at least six grid points with the archive. [Result and replay](octic-classes.md#the-archived-conic-factors-satisfy-the-same-six-bounds)

**B29 done (Codex), 6 December 2026.** Exact evaluation of all 376,992 five-point sets recovers the 5,896 six-or-more-point nonsingular conic supports with no difference from the archive. All 294 line supports satisfy the six weight bounds. The all-degree obstruction now allows every line and conic factor in the symmetric jet construction. **Next (B30):** test cubic factors using the line and conic intersection bounds and the fact that an irreducible cubic has at most one double point. [Proof and replay](octic-classes.md#exhaustive-line-and-conic-obstruction-at-six-profiles)

**B30 done (Codex), 6 December 2026.** The line-bound enumeration finds 1,048 multiplicity profiles above a weight-three threshold. Their exact cubic interpolation matrices all have full column rank. This extends the six symmetric-jet obstructions to cubic factors. **Next (B31):** at $(.3888,.4304,.5907,.0657)$, find the dual of the cheapest line-and-conic Bézout cover of the rational weights and use it to identify cubic supports that reduce its weighted degree. [Proof and replay](octic-classes.md#cubic-factors-satisfy-the-same-six-bounds)

**Conditional B23 calculation.** Applying all B11 edges to those 185 open corners leaves 812 unresolved in the polynomial search, including 162 outside the old B11 residual union. Follow-up columns need the record-frontier replay. The full B11 list still needs the content and endpoint checks described above.

**B21 height joins at the B23 frontier.** A row-wise integer Hadamard bound and the jet lifts give three further exclusions within the checked 62-edge range, using the B21 recorded ranks. The bound by total jet order gives 15 within the conditional 812-corner frontier. [Proof and replay](octic-classes.md#integer-height-bounds-for-the-recorded-symmetric-jets)

**Earlier Q4 trace calculation.** In the normalized unequal-coefficient branch, let $M$ be multiplication by $U$ on $\mathbb Q[x]/V$ in the basis $(1,x,x^2)$ and $d=\det M$. Let $Z=U S$, where $S$ has coefficient vector $\operatorname{adj}(M)(1,0,0)^\mathsf{T}$. In $A=\mathbb Q[x]/(UV-T)$ set $K=(Z/U)((Z-d)/V)$ and $E=\operatorname{tr}_A(K)$. Newton sums give $\operatorname{tr}_A(Z)=3d$ and make $E$ independent of $T$. Since $Z^2=dZ+TK$ in $A$, the balanced trace condition fixes $T=5d^2/(2E)$. The final proof uses the outer quartic and middle quadratic to eliminate the remaining coefficients. [Prior reduction](cubic-quotients.md#reduction-to-the-two-row-one-cubics)

**B12 done, 5 December 2026 (Claude): the content premises at 67376 are certified, after raising the start where the archived premise is false.**

- The archived premise $\log D_m\ge Gm$ for $m\ge M_0$ (with $G$ at $49/50$ of the rate) is false as stated for at least 354 of the 1,363 edge shapes. For example, at $(31,24,8)$, $\log D_{2006}/2006=3.679<G=3.694$. These are small-$m$ fluctuations. *Bounded computation, all slopes.*
- `verification/octic-b12/content-certificate.py` certifies all 1,363 shapes for $m\ge M_0'$. It uses an exact sieve to $10^7$, a bracketed $\vartheta$ table to $10^8$, then the explicit bounds of Büthe and Dusart. 447 shapes need $M_0'>M_0$, up to $63{,}207$. Stopping the exact range at $10^6$ certifies only 5 shapes. *Replayed certificate.*
- With $M_0'$, all 933 active edges pass the B9 endpoint inequalities above $2^{4\cdot10^6}$; 37 fail at $2^{1698583}$. Two exact CRT steps give ES(8) in $67376\bmod88200$ for $n\le2^{4348354}$, on top of the paper's $2^{1698583}$ (`verification/octic-b12/bootstrap-67376.json`).
- So $67376$ is closed at all heights, conditional on three reported inputs: the record frontier, the 20 pencils and the three pair alternatives. It also rests on the reported finite range from which the bootstrap starts. [Note](octic-classes.md#content-certificates-for-the-67376-edges)
- The 2,257 B11 edges at $72226$ use the same premise and need the same recheck.

**B17 done, 5 December 2026 (Claude): what polynomial columns can do at index eight.**

- Kummer labels add no capacity. The LP dual already splits rough capacity among label points, and full carries cost nothing at $p\le7$. *Algebraic.*
- **14752:** 102 of the 294 failing corners have a line-and-conic Bézout obstruction, so no polynomial column of any degree certifies them. At $(.2752,.2918,.3185,.2642)$ this is an exact rational certificate (`verification/octic-b17/check-curve-obstruction.py`). That class needs a raised frontier at those corners.
- **72226:** none of Codex's 1,176 residual corners is obstructed. A cone program (curve factors times an expected-dimension residual) gives columns with positive gain at 735 of them. The other 441 need uniform raises under $.007$, against about $.03$ with the pool. This is a bounded experiment: non-speciality is assumed.
- **B18 checkpoint:** at the 72226 residual corner $(.4990,.3235,.6233,.0248)$, a column of degree 346 has an exact certificate. It is coordinate lines with $h=(35,30,24,12)$ times a residual of degree 143. Its $5249\times5256$ symmetric jet matrix has full row rank modulo $2147483629$, so Plasma's lemma makes it nonvanishing at physical points. Gain $+.279$. It closes 10 residual corners. Its Hadamard cutoff, about $2^{8\cdot10^6}$, lies above the paper's finite range $2^{1698583}$. Dense rank reaches about 177 of the 735 corners with $v<1$.
- **B18 heights:** the provable column-Hadamard bound is a factor of about $1.7$ above the finite range $2^{1698583}$. Across the residual corners, a uniform raise of median $.010$ (max $.018$) brings $v\le.99$, enough for a high-degree column to fit inside the finite range. With the pool alone the raise needed was about $.03$.
- **B19 stopped (bounded experiment):** one-coordinate thresholds for $v\le.99$ are about $.04$, and the eight Lehmer seeds' clauses reach only 147 of the 1,176 residual corners (best margin $-.0185$). Single and joint clauses from these seeds are exhausted at the residual frontier.
- **B20 done:** three exact CRT bootstrap steps, using only the canonical divisor, extend ES(8) in class $72226$ from $2^{1698583}$ to $n\le2^{6957362}$ (`verification/octic-b20/crt-bootstrap.py`, 19 minutes). The B18 column (cutoff about $2^{4.3\cdot10^6}$) is inside, so that residual corner closes at all heights, conditional on the frontier premises.
- **B21 stopped (replayed certificates, conditional on the frontier premises):** 18 exact columns of degree 321–674 (symmetric jet matrices of full rank modulo $2147483629$) give positive gain at 134 of the 1,176 residual corners. `verification/octic-b21/check-cover.py` rechecks every gain in integers. Only 8 corners (1153–1159, 1175) have estimated cutoffs inside $2^{6957362}$; the median is $2^{5.9\cdot10^7}$. Dense rank stops at $v\approx.9964$. Parallel saturated lines meet at infinity and cost a unit of rank (corner 851, lines $X=0,3$ and $Y=0,3$). Castelnuovo line peeling, alone or followed by dense rank, wastes about 7% of the degree against a margin of $.35\%$. [Note](octic-polynomial-reach.md#b21-exact-columns-cover-134-residual-corners)
- **Running:** five more CRT steps at $72226$ from $2^{6957362}$ (`verification/octic-b20/bootstrap-72226-continued.json`). Four are done, the fourth reaching $2^{45595703}$ (`bootstrap-continued.log`). When they finish, record the range and rerun `verification/octic-b21/cutoffs.py BITS`.
- **B22:** see the block at the top.

**B13 done, 5 December 2026 (Claude; bounded experiment): the distinct-row class 14752 is short by a few hundredths.**

- 294 of the 466 record corners for rows $(0,1,2,3)$ fail the row-only LP with the generic column pool. The uniform raise that certifies them has median $.021$ and maximum $.066$.
- The square-centre class $72226$ shows the same scale ([Claude's B11 handoff](coordination/b11-handoff/README.md)).
- B16 started: block adjustment turns Lemma alt into a joint clause $yZ-S(y)>2$, $y\Omega>S(y)$. With the existing edges it gains nothing at $72226$, because those edges have $\Omega\approx0$. [B16 note](octic-sharpened-pade.md)
- B16 stopped: a 48,000-shape search for the joint clause closes 18 of 348 corners at $72226$ (was 15). [B16 note](octic-sharpened-pade.md)
- B17 followed; see above.

[Note](octic-distinct-rows.md)

**Q3, 5 December 2026: centred reflection and equal quadratic coefficients are excluded.**

- Proposition 9 treats $V(x)=-U(-x)$ after a rational translation. Comparing the odd column difference on the three row-two factors leaves a one-variable equation. Its two rational roots force common factors in $U,V$. The case with no quadratic term in $U$ is also impossible.
- When the row-one cubics have the same quadratic coefficient, constant difference makes $D^2$ constant on row two. For linear difference, the three label quadratics have an explicit product. Exact elimination forces the middle quadratic to lose its leading coefficient.
- **Next action:** Q4. Normalize the unequal-coefficient branch to $U=x^3+px+q$ and $V=x^3+x^2+rx+s$. Form the five-parameter equations using the trace reduction and eliminate on the locus $T\ne0$, $\gcd(U,V)=1$, with $T=1/L$.

[Reflection proof](cubic-quotients.md#excluding-the-centred-symmetric-sextic) · [Equal-coefficient proof](cubic-quotients.md#when-the-row-one-cubics-have-the-same-quadratic-coefficient)

**Q3 first calculation, 5 December 2026: reduced the balanced sextic to two monic cubics and one scalar.**

- The row-one labels give the unique column interpolant of degree below six modulo $UV$. At row two the remaining freedom is a constant, fixed by the trace. The cubic label identity and the second trace $10$ then enforce the balanced $(2,2,2)$ pattern exactly.
- **Next action:** Center the symmetric branch $V(x)=-U(-x)$ and use the even sextic and odd part of the column to eliminate the remaining coefficient variables. A solution here must still satisfy the integral column conditions.

[Algebraic reduction](cubic-quotients.md#reduction-to-the-two-row-one-cubics)

**B15 parked, 5 December 2026: the first line-and-conic test leaves the $72226$ profile open.**

- The weighted degree needed to cover the hard corner is approximately $1.08049$ with inequalities for every tested line and conic, and $.93652$ without those inequalities. A Bézout certificate needs degree at most one and must check its own support. The numerical gap leaves that possibility open.
- **Next action:** Q3. Reduce the balanced sextic conditions at index three before searching rational solutions. Claude is working on B12 and B13.

[Octic result and replay](octic-classes.md#line-and-conic-obstruction-test-at-the-hard-corner) · [Balanced sextic system](cubic-quotients.md#a-rational-family-of-relaxed-columns-with-middle-group-n13)

**B14 done, 5 December 2026: exact one-coordinate LP thresholds at the hard $72226$ corner.**

- At $(.4503,.4003,.6233,.0196)$ the least targets on the $10^{-4}$ mesh for a positive gap are $(.4853,.4382,.6612,.0490)$, one coordinate at a time. The exact duals cover all 90,933 archived columns. The positive witnesses use the earlier eligible pool.
- The 32 archived edges for this prime partition and the bounded 859-seed coefficient scout all miss the one-edge targets. The latter is a numerical comparison over the specified domain.
- B15 tested an all-degree weighted polynomial obstruction using lines and conics through the 36 residue points.

[Exact thresholds and replay](octic-classes.md#exact-one-coordinate-targets-at-72226)

**B11 done, 5 December 2026: conditional refinement at index eight, class $72226\bmod88200$.**

- An exact Pell enumeration gives eight seeds. Directed endpoint checks give 2,257 edges from three seeds, conditional on their content premises. The 212 maximal target vectors refine 211 of the archived 348 unresolved corners and give 4,728 minimal corners.
- The retained column pool gives 3,552 exact rational positive gaps. The remaining 1,176 corners include 137 unchanged original corners. At $(.4503,.4003,.6233,.0196)$, the best tested edge falls short by $.0028$ at two and $.0034$ at three.
- **Next action:** B14. Measure the minimum one-coordinate raises needed for a positive polynomial gap at this residual corner, then screen coefficient seeds against those targets. Claude is working on B12 and B13 in parallel.

[Octic note and replay](octic-classes.md#conditional-refinement-at-72226) · [Residual frontier](../verification/octic-72226/remaining-corners.json)

**B9 done, 5 December 2026: the 67376 frontier is derived, and all its Padé edges pass the endpoint checks.**

- Replayed: the record's 948 corners for rows $(0,2,1,1)$, branched on the 1,363 edges of `i8_edges_67376_all98.json`, give exactly the 19,335 stored corners; 933 edges change the frontier. Every edge passes, at 384 bits, the inequalities that the $20826$ `--pade` check verifies.
- With B5 and B8, class $67376\bmod88200$ is closed at all heights, conditional on four reported inputs: the record frontier (shared with $20826$), the content premises of the 933 active edges, 20 pencils and three pair alternatives.
- Queue review: of the 127 open classes at index eight, 119 have four distinct rows and no square-centre identity. Only $72226$ shares the centred pattern with $67376$.

[Octic note](octic-classes.md#how-the-67376-frontier-was-derived) · [Checker](../verification/check-octic-67376-edges.py)

**Q1 done, 5 December 2026: the outer allocation product at index three satisfies $m\ge\max(101,2\sqrt u+1)$.**

- Replayed: `node verification/check-cubic-outer-allocations.mjs 99` covers $7\le m\le99$ (11,480 branches, about nine minutes). The one branch it cannot close itself, family II at $m=99$, goes to `node verification/check-cubic-m99-jacobi.mjs`, which asserts a Jacobi witness at each of the 19,032,486 states of its orbit.
- Each further product needs its own replay (Proposition 7), so this is a bounded gain, not a route to the open regime.

[Cubic note](cubic-quotients.md#replay-for-larger-fixed-allocation-products)

**B7 done, 5 December 2026: the dcanter64 band at index three is implied by Proposition 8.**

- Proposition 8, proved: write $n=Qj+R$. Every bad cubic column has $R\ge13$, $C_0\mid R-2$ and $n-1\le3(R-1)(Q+R-1)$, so $R>\min(j/12,\sqrt{(n-1)/12})$. The elimination step $G\mid Qs+R-t$ is theirs. The rest uses $C_0\ge11$ and $n-1=\lambda UV$.
- Their band $T=R+2(Q-1)\le16$ then has $n\le586$, far below $2^{61}$. Their other claims at three were already implied. The repository has no commit after 31 October.

[Quotient and remainder](cubic-quotients.md#quotient-and-remainder-of-the-column)

**B10, 5 December:** Proposition 8 and (32) follow from the labels on rows one and two, so the relaxed family (29) satisfies them; no range of columns is excluded without new row-zero input. [Cubic note](cubic-quotients.md#quotient-and-remainder-of-the-column)

**B8 done, 5 December 2026: every corner of the stored 67376 frontier has an exact certificate.**

- Replayed: the screen's 19,277 stored primal solutions give exact positive gaps, the least being $3.59\cdot10^{-5}$. With constants computed as for $20826$, every certificate applies above at most 135,112 bits. The 20 pencils used have nonvanishing cutoffs at most $2^{297923}$. All of this is below Chhoda's bound $2^{1698583}$.
- With B5, all 19,335 corners are certified. The class $67376\bmod88200$ is therefore closed, provided three reported inputs hold: the 20 pencils, the pair alternatives, and the frontier's coverage.
- Not reproduced: refining the 120 base corners by the archive's 473 edges gives 14,408 corners, of which 12,296 lie above no stored corner. So the frontier's derivation uses inputs that these files do not record.

[Octic note](octic-classes.md#every-corner-of-the-67376-frontier-has-an-exact-certificate) · [Replay](../verification/check-octic-67376.py)

**B5 done, 5 December 2026: the 58 open corners at $67376\bmod88200$ close under the pair alternatives.**

- Exact LP certificates, replayed here: in each of the four branches given by the borrowed pair alternatives, every corner has a positive gap. The least is $.00213$. The certificates use six explicit quartics and three of Chhoda's interpolation pencils, of degrees 92, 90 and 135.
- The height thresholds are below $35{,}000$ bits, and the nonvanishing cutoffs are at most $2^{58594}$. Both are far below Chhoda's bound $2^{1698583}$.
- Still needed for the class: certify the other 19,277 frontier corners, which come from an exploratory screen. The pencils and the pair alternatives remain reported inputs.

[Octic note](octic-classes.md#all-58-corners-close-with-the-screens-own-columns) · [Replay](../verification/check-octic-67376.py)

**B4 stopped, 5 December 2026: index six is parked as P7.**

- In the pattern $(2,1,0)$ the rows are the $S$-unit pair $5^cQ_0-2^{a-1}u_2=1$, $2\cdot5^cQ_0-3^bu_3=1$. Bounded cofactors are effectively finite (standard reduction).
- At the hard box, cofactors near $h^{.31}$ make Matveev's bound fail by a factor of about $.31K\log\log h$, with $K<1.6\cdot10^{11}$. This is the index-five obstruction. The configurations form a two-parameter family in $(a,c)$.
- The cubic column identities (6) carry $3^b$ where index three had $\lambda\le3$. The size product forces $H\ge c\,h^{1.886}$, so their parameters satisfy $r\ge c\,h^{.596}$ and $e\ge c\,h^{.906}$, and none is bounded.

[S-unit form and column identities](six-seven-bridge.md#the-inverse-configurations-as-s-unit-equations)

**B3 done, 5 December 2026: the allocation test for twice-square rows needs the product $m$ fixed.**

- Proposition 7, proved: for every odd $m$, with $m-1=v_02^{d_0}$, two parameter choices have exact solutions of (16) at $d=d_0$ with an inadmissible column. A third appears when $m+1$ is a power of two. These solutions pass every congruence and square test.
- So every $m$ leaves progressions through $d_0$, and closing $d\ne d_0$ needs a Jacobi step with the constant $16K^3-8K+1$ or $16K^4-16K^3-8K^2+8K+1$ at $K=m-1$ (or a third quartic). That step depends on the doubling orbit modulo the constant.
- Replayed: for $7\le m\le97$ the 96 branches that reach the Jacobi step are exactly these families. The hard progression at $m=99$ in Q1 is family II.

[Algebraic families](cubic-quotients.md#algebraic-families-that-every-square-test-retains) · [Replay](../verification/check-cubic-outer-allocations.mjs)

**B2 stopped, 5 December 2026: the cubic sector of bounded $bd$ is parked as P6.**

- Proposition 6, proved: for each fixed pair $(e,r)=(bd,H/(Q_1A))$, the columns lie on a genus-one quartic, so there are effectively finitely many at every $h$ and $u$.
- Identity (31), proved: with $\alpha=\lambda(j-1)/B-eB$ and $\delta=\lambda(k-1)/B-eB$, $\alpha\delta=e(eB^2+\lambda)$ and $\lambda\alpha/(2e)<r\le2\lambda\alpha/e$ for the smaller factor. So bounded $r$ means bounded $\alpha$, which Proposition 6 covers.
- Unresolved branch: bounded $e$ with an intermediate divisor $\alpha\to\infty$, that is, the surface $B(eB+\alpha)^2+\lambda(eB+2\alpha)=\lambda\alpha2^hu$. It is neither a curve nor a Thue–Mahler equation. A heuristic count gives $N^{-1/4+o(1)}$ expected columns near $N$.
- Bounded experiments: no dyadic row in the point search of (30) with $e,r\le60$ and $B\le2\cdot10^5$, and no candidate on 7,031 dyadic rows with $h\le52$, $u\le499$ and $e\le10^5$.

[Bounded pairs](cubic-quotients.md#bounded-bd-and-bounded-hq_1a) · [Replay](../verification/check-cubic-bounded-bd.mjs) · [Dyadic search](../verification/check-cubic-bounded-bd-dyadic.py)

**B6, 5 December: at index five, contact along the smooth rows gives only the smooth power already in $H^3H_1^2H_2$.**

- Proposition 5, proved: in both quintic classes, $6\tau<3-6\mu-5\nu$ for the column order at the origin, and $5\sigma<3-6\mu-5\nu$ at a row-one label. At the sample profiles these are $\tau<.0867$ and $\sigma<.104$ in class 64, and $\sigma<.0667$ and $\tau<.08$ in class 9.
- Lines and conics through the fifteen points reproduce exactly these values. So do cubics, which were tested at the class-64 origin.
- Exact Bézout certificates show that no polynomial of any degree excludes column orders up to $1/20$, $3/50$, $1/40$ and $7/200$ in the four cases. The interval in between is open.

[Quintic note](quintic-columns.md#column-orders-and-contact-along-the-smooth-rows) · [Replay](../verification/check-quintic-contact.py)

**B1, 5 December:** rows one and two alone admit $B\sim n^{1/3}$ on the rational cubic $n=(2y^3-9y^2+9y+4)/2$, $j=(y-2)(y+1)(2y-3)/6$. Row zero excludes it, because $\gcd(n,j)\mid16$. So any exclusion of the middle sector must use $u/\eta\mid j$ or $3u^3<2^h$. [Cubic note](cubic-quotients.md#a-rational-family-of-relaxed-columns-with-middle-group-n13)

**A3, 5 December:** tangent polynomials at index four give $3^{5s}G_{r_3}^2<27n$ (interior), $3^{5s}uG_{r_3}^2<1130n$ (endpoint) and $2^{\min(6t,a)}g_oI<n$ in the class $48\bmod72$. A2's LP error is corrected. Q2: $R$ adds nothing at index three. [Tangent note](quartic-row-three.md)

**V1, 4 December:** Plasma's closures at seven and nine replay in full, with no discrepancy. [Replay note](v1-plasma-replay.md)

**A2, 4 December:** in the class $48\bmod72$, $2^{6t}g_o^3E<4n/15$, with a barrier at the sample profile. [Two-adic note](quartic-two-adic.md)

**Latest research checkpoint (1 December): at index three, the near-threshold column orders reduce to fixed binary cubics.** For any fixed upper bound on $h-6t$, (24) effectively bounds the bad pairs, including varying $u$. Equation (25) gives the analogous reduction for $h-3s$ with bounded $u$. On dyadic rows, the replay gives $h-6t\ge7$ when $\lambda=1$, $h-6t\ge4$ when $\lambda=3$, and $h-3s\ge6$ when $\lambda=1$. The open regime allows growing gaps and growing allocations. [Boundary reductions and checks](cubic-quotients.md#effective-finiteness-near-the-two-adic-thresholds)

## Start here

0. Run the external sweep in [external status](external-status.md) and log what changed. The 5 December 2026 sweep found four preprints on the strict threshold in large-$i$ rational bands and checked the merged Left to Solve rational-band reduction. The working frontier remains $\{3,4,5,6,8\}$. [Sweep log](external-status.md#5-december-2026)
1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Work on the **Now** item in the [research queue](attack-plan.md#active-queue). Its entry gives the reason, first calculation, checkpoint and stop rule. Quick tasks can run alongside it. The [status table](attack-plan.md#status-by-index) summarizes every index.
3. Before finishing, update the queue under its [rules](attack-plan.md#changing-the-queue), add a line to its change log, and replace the first paragraph of this page with the new checkpoint.

The [quartic model](quartic-columns.md) and [conic follow-up](quartic-power-pairs.md) exclude the two classes through $10^{1000}$ in an independent replay and exclude unit rough cofactors at all heights. Chhoda's archive already gives stronger bare cofactor constants and also enumerates inverse rows. The [invariant comparison](canonical-blocks.md) identifies precisely what the common-column grouping and higher digits add. The intermediate growing-cofactor branch remains open.

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)
- The [quartic exponent checker](../verification/check-quartic-power-pairs.mjs) with argument $1000$ checks 6,947,892 exponent pairs per class through $10^{1000}$. Its four surviving rows all have $Q_0=1$, and the unit-cofactor proof reduces them to the shorter column replay. [Exponent enumeration](quartic-power-pairs.md#enumeration-in-the-exponent-plane)
- The [67376 checker](../verification/check-octic-67376.py) verifies all 19,509 corner and branch certificates exactly, with constants, recomputes every explicit cover and checks the pencil covers. It needs the archive's `w14/own` directory. [Octic note](octic-classes.md#all-58-corners-close-with-the-screens-own-columns)
- The [six-to-seven checker](../verification/check-six-seven-bridge.mjs) checks the explicit degree-20 product, strict six point profile, 9,378 conic tuples, one rational seven leaf and 192 source margins. The [six power-pair checker](../verification/check-six-power-pairs.mjs) enumerates 4,742,851 pairs through $h=10^{1000}$, retaining zero rows in the hard box. [Replay instructions](six-seven-bridge.md#replay-and-exact-row-enumeration)
- The [canonical-block checker](../verification/check-canonical-blocks.mjs) checks 694,675 prime valuations including active and inactive $p=i$ cases, 13,456 quartic invariants, and two full-Lucas controls with additional divisibility. [Formulas and controls](canonical-blocks.md)
- The [quintic column checker](../verification/check-quintic-columns.mjs) verifies ten explicit products, the integer bounds and 61,582 low-label comparisons. The [quintic power-pair checker](../verification/check-quintic-power-pairs.mjs) tests 6,949,986 exponent pairs per class through $10^{1000}$ and retains no rows in the complete target boxes. [Proof and domains](quintic-columns.md)
- The [octic frontier replay](../verification/check-eight-frontier.py) checks 948 archived scalar witnesses, the $7/6$ endpoint, and the rank of the selected-overlap jet matrix. The [octic column checker](../verification/check-octic-columns.mjs) checks the explicit carry bounds and 4,739,532 exponent pairs through $h=10^{1000}$. No candidate satisfies the four-cofactor box there. [Replay instructions](octic-classes.md#reproduction-and-bounded-exact-rows)
- The [cubic checker](../verification/check-cubic-quotients.mjs) also proves the threshold identities (27) and (28) by grid evaluation.
- The [two-adic quartic checker](../verification/check-quartic-two-adic.mjs) checks the identities for $Q$, the divisibility $2^{6t+2}g_o^3Q_1^3Q_2^2E\mid HQ$ on 2,000 constructed class-48 columns, and the barrier certificate in exact arithmetic. [Proposition and barrier](quartic-two-adic.md) [Identities](cubic-quotients.md#the-first-order-expansion-of-24-repeats-the-product-of-1)
- The [bounded-bd dyadic search](../verification/check-cubic-bounded-bd-dyadic.py) tests 7,031 dyadic rows for columns with $bd\le10^5$ and finds none. [Divisor form](cubic-quotients.md#bounded-bd-and-bounded-hq_1a)
- The [bounded-pair checker](../verification/check-cubic-bounded-bd.mjs) verifies (30), its discriminant and the degenerate cases, and replays the point search for $e,r\le40$. [Bounded pairs](cubic-quotients.md#bounded-bd-and-bounded-hq_1a)
- The [quintic contact checker](../verification/check-quintic-contact.py) verifies the four barrier certificates exactly, recomputing every multiplicity, contact order and irreducible factor. [Contact](quintic-columns.md#column-orders-and-contact-along-the-smooth-rows)
- The [middle-family checker](../verification/check-cubic-middle-family.mjs) proves the factorizations and Bézout identity of the cubic family (29), tests every low label on 11,111 members directly, and finds no dyadic member through $h\le4000$. [Family](cubic-quotients.md#a-rational-family-of-relaxed-columns-with-middle-group-n13)
- The [row-three checker](../verification/check-quartic-row-three.mjs) checks $T$, $U$ and $R$ by exact Taylor shifts, the three-adic and two-adic orders, and the size bounds. It also tests the divisibilities of Propositions 2–4 on 6,000 constructed class-48 columns. [Tangent note](quartic-row-three.md)
- The [cubic checker](../verification/check-cubic-quotients.mjs) validates the periodic tests and the bounded exclusion through $10^9$ under the known dyadic reduction. The new row-only restriction retains 207 of the 387 tested rows. [Cubic replay](cubic-quotients.md#bounded-replay)
- The [small cubic group checker](../verification/check-cubic-small-groups.m) compares two Magma integral-point routines on six fixed quartics. The returned points exclude the three surviving periodic branches at all heights after the exponent, sign and column checks. [All-height calculation](cubic-quotients.md#all-height-exclusion-of-the-three-small-branches)
- The [square-split Magma checker](../verification/check-cubic-square-splits.m) enumerates the four outer-group quartics with $m\le3$ on twice-square rows. All the integral points have $n\le32$. [Outer-group reduction](cubic-quotients.md#twice-square-rows-with-an-outer-group-close-to-one-full-factor)
- The [cubic checker](../verification/check-cubic-quotients.mjs) also verifies the exact exponent residue sets at $m=5$ and calculates both finite Jacobi-symbol cycles. Together they close this case at every height. [Jacobi-symbol proof](cubic-quotients.md#jacobi-symbol-exclusion-at-factor-product-five)
- The [larger allocation checker](../verification/check-cubic-outer-allocations.mjs) verifies the periodic and Jacobi exclusions for all odd $7\le m\le97$. Only rows at most 18,432 remain from the explicit progressions. [Larger fixed allocation replay](cubic-quotients.md#replay-for-larger-fixed-allocation-products)
- The [dyadic boundary checker](../verification/check-cubic-dyadic-boundary.m) replays the unshifted and shifted binary cubic exclusions. It checks 61 irreducible forms and verifies the four reducible factorizations used in the proof. [Boundary reductions](cubic-quotients.md#effective-finiteness-near-the-two-adic-thresholds)

## Working frontier

The frontier is $\{3,4,5,6,8\}$. It uses the published computer-assisted closures at seven and nine, replayed independently in full at both indices (V1); the review of their deductions is outstanding (P5). Use the Phase 1 record for which claims rely on which inputs. The first-pass order $4\to6\to5\to8\to3$ is complete, and the queue now ranks the work by evidence. [Status by index](attack-plan.md#status-by-index) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
