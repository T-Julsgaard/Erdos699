# Phase 1 research record for Erdős Problem 699

**Literature cutoff 1 December 2026.** A triple is admissible if $1\le i<j\le n/2$, and bad if no prime $p\ge i$ divides both $\binom ni$ and $\binom nj$. This is Erdős and Szekeres's 1978 Conjecture 1, equation (4), also recorded in Guy's *Unsolved Problems in Number Theory*, B31. The original proves that the gcd is greater than 1. The stricter threshold $p>i$ already fails at $(n,i,j)=(28,5,14)$, whose gcd is $2^3\cdot3^3\cdot5$. Both the original and the forum also give strict-threshold exceptions at $i=2,3$. [Original paper][ES78] · [Bloom's problem entry][Problem] · [Forum][Forum]

## Status and evidence

| Scope | Best evidence located | What remains to verify |
| --- | --- | --- |
| $i=1,2$ | Elementary proof. The entire $\binom ni$ comprises primes $\ge i$. The transfer identity below would force it to divide the strictly smaller $\binom ji$. | Complete by direct argument. [Van Doorn–Rocca, Proposition 3.1][vDRfirst] |
| $j\le 3i/2$ or $n=2j$ | Price and GPT-5.6 Sol's public proof claim was accepted by Thomas Bloom in July. Bloom provides the near-diagonal argument. The central case has its own argument and finite checks in the manuscript. | Curator-reviewed partial result. [Price manuscript][Price] · [Bloom's exposition][Bloom] |
| $i\ge290$ | Chhoda's analytic proof plus two finite checks. The archived Lean theorem has the intended statement and a published kernel receipt with one additional axiom, Dusart's Proposition 6.8. Both finite checks were independently reproduced here. | A fresh Lean build and formalization of the prime-gap input. [Chhoda, §3 and archive][Chhoda] · [Dusart, Proposition 6.8][Dusart] |
| $10\le i\le289$ | Chhoda's computer-assisted proof claim, with a second public route through Plasma's separate calculation and the earlier Price/van Doorn–Rocca arguments. | Full replay of the finite and infinite-tail certificates. The two routes share several analytic ingredients. [Chhoda, §§4–7][Chhoda] · [Plasma proof map][PlasmaProofs] |
| $i=7,9$ | Plasma's 19 October claim gives explicit infinite tails and certified finite exclusions that overlap. Both calculations have source, records, and replay instructions. | Pending review. On 4 December 2026 the combined checkers replayed in full here at the pinned revision, with every certificate and joint witness digest matching ([V1 note](v1-plasma-replay.md)). The deductions and Lean verification have not been independently checked. [Claim][PlasmaClaim] · [Proof map][PlasmaProofs] · [Checkers][PlasmaChecks] |
| $i=4,5,6,8$ | Van Doorn–Rocca's fixed-index finiteness proof, Chhoda's bounded exclusions and residue restrictions, and later column and cofactor restrictions. | Effective global bounds or direct exclusions for each index. [Van Doorn–Rocca, Theorem 4.4][vDRfirst] · [Chhoda, §8][Chhoda] · [Remaining cases][Remaining] |
| $i=3$ | Cubic reductions and bounded computations. Plasma gives global finiteness conditional on rational $abc$. | Unconditional global finiteness and nonexistence. [Chhoda, §8][Chhoda] · [Cubic notes][Cubic] · [Conditional proof][ABC] |

The public record supports five research targets, $3,4,5,6,8$, if the later certificates at seven and nine pass review. The join at seven is a tail for $n-6\ge10^{100000000}$ and a finite proof through $n\le10^{100000001}$. At nine the corresponding conditions are $n-8\ge10^{241547627}$ and $n\le10^{241547629}$. The joins use directed Padé estimates, position-weighted polynomials and a finite certificate. Both overlaps can be read directly from the stated endpoints. The default replays regenerate roughly 9.81 million and 11.60 million joint witnesses respectively. The documented quick mode checks the recorded bindings and endpoints while skipping witness regeneration. [Seven and nine proof details][SevenNine] · [Replay guide][PlasmaChecks]

The problem page still labels the original question falsifiable. Its later July version credits Price's partial cases and records finiteness in $n$ for fixed **both** $i$ and $j$. Van Doorn and Rocca's stronger statement is finiteness in $(n,j)$ at fixed $i\ge4$. Their first manuscript gives the explicit uniform cutoff $i\ge1476$. A later joint manuscript uses a binomial Toeplitz determinant to get a quantitative bound on the gcd and proves finiteness of exceptions to $p>i$ over all $i\ge4$. It states a cutoff of $1000$ without the calculation. Plasma gives the supporting calculation with cutoff $906$. Neither cutoff governs the best current claimed range. [Problem][Problem] · [Proof claims][ForumClaims] · [Van Doorn–Rocca manuscripts][vDR] · [Second manuscript notes][vDRsecond]

### Forum and proof-claims contributions

- The live claims tab has two entries. Liam Price's claim for $j\le3i/2$ or $n=2j$ is marked accepted. Wouter van Doorn and Stefano Rocca's claim for $i=1,2$ and $i\ge1476$, with ineffective finiteness at $4\le i\le1475$, is listed without that mark. [Proof claims][ForumClaims]
- Marco Del Pin's sufficient condition $\binom{2j}{i}\ge\binom ji^2$ and Bloom's explanation concern bounded columns. Del Pin's ratio is decreasing in $j$, making the excluded columns an initial interval for fixed $i$. A separate July 25 post gives the necessary bound $n^{i-\pi(i-1)}\le j^i$ by combining $V_i\mid\binom ji$ with $U_i\le n^{\pi(i-1)}$. Coupled with the terminal-prime shortcut, it excludes wider small-column ranges as $i$ grows. [Del Pin][SmallColumns] · [Bloom's reply][BloomColumns] · [July 25 bound][ForumEnvelope]
- The problem page links Paul Lee's OEIS A399402, a catalogue of rows with an exception to the **strict** threshold $p>i$. The examples for $i=3$ in the forum and the Left to Solve bounded census include rows of the form $3^m+1$. The computations do not establish an infinite exceptional family. [Cong Lu's report][CongForum] · [OEIS A399402][StrictOEIS] · [Left to Solve notes][LTSNotes]

### Left to Solve contributions

- On 7 December the cubic step was split into four branches by the number of distinct primes in $\lfloor n/2\rfloor-1$ and divisibility of $\binom n3$ by 3. The submitted proof for the at-most-two-prime branch with $3\mid\binom n3$ reports a local Lean check and is open as of 9 December. Plasma already claims the full at-most-two-prime exclusion on even rows. The open companion reduction for $3\nmid\binom n3$ gives two systems with $n=DA$, $j=At$, $B\mid t(D-t)$ and $C=(n-2)/2$ split between two of $j,j-1,j-2$. Here $(D,B)$ is $(3\cdot2^a,n-1)$ or $(2^a,(n-1)/3)$. Both exclusions are required. [Merged split](https://github.com/lefttosolve2/open-math-agents/pull/214135) · [Open proof](https://github.com/lefttosolve2/open-math-agents/pull/239301) · [Open companion reduction](https://github.com/lefttosolve2/open-math-agents/pull/238396) · [Plasma claim][PlasmaClaim]
- On 9 December the far-range branch $j^3<n^2$ gained a merged formal reduction retaining $4\le i\le26$ and $i=32$. For any $u<i$ and maximum power $q=p^{v_p(n-u)}>i$ with $p\ge i$, its hypothetical counterexample satisfies $j\bmod q+(n-j)\bmod q=u$ and $p\nmid\binom{\lfloor n/q\rfloor}{\lfloor j/q\rfloor}$. Both remaining exclusions are hypotheses. The strict conjecture gained a separate three-hypothesis reduction on 7 December, including the unresolved central family $n=3^k+1$. [Far-range reduction](https://github.com/lefttosolve2/open-math-agents/pull/232420) · [Strict reduction](https://github.com/lefttosolve2/open-math-agents/pull/162039)
- On 5 December Left to Solve credited drdedge with a Lean-checked proof of R2.H1, the $i=1,2$ cases. This adds formal evidence for the elementary cases in the table. R2.H2 ($i=3$) and R2.H3 ($i\ge4$) remain open in that reduction. [R2.H1 result](https://lefttosolve.com/p/Erdos699.erdos_699.R2.H1) · [Main entry][LTS]
- The main declaration is still open. Marcus Buffett's reduction R1 separates a near-diagonal case and a simultaneous-carry case after reducing to $i\ge3$ and $n\le j^2$. PrimordialAA's 28 November certificate covers H1. For $2j\le3i$, it supplies a divisor of $\binom ni$ exceeding $\binom ji$ whose prime factors are all at least $i$. The transfer identity then gives the common prime in that subrange. The certificate records a platform Lean check. [Main entry][LTS] · [H1 statement][LTSH1] · [Signed receipt][LTSH1Cert]
- H2 asks for one prime $p\ge i$ with at least one base-$p$ carry for each coefficient, possibly at different powers. The public descendants split at $j^3=n^2$ or use a three-way gcd to isolate the cubic case. In the $j^3<n^2$ subbranch, witeg4's reduction leaves hypotheses for $4\le i\le26$ and $i=32$, with further row bounds. These are reductions of that subbranch. Its remaining hypotheses and the large-$j$ branch still appear open. [H2 and descendant links][LTSH2] · [witeg4's intermediate step][LTSWiteg]
- RainRat reports local Lean checks with the standard axioms for $i=1,2$ by divisor transfer, all admissible triples through $n=12$, and the H2 subcase $p\mid n$, $p\nmid i$, $v_p(n)>v_p(j)$ for a prime $p\ge i$. In the latter subcase the two carry levels can be taken as $1$ and $v_p(j)+1$. The public notes include source for those claims. The attached GitHub proof diffs were unavailable during this check. [Left to Solve notes][LTSNotes]
- The 30 November note by `tsalderton-source` reports a larger cubic search through $n\le10^{23}$, and separately for all rows with $v_2(n)\le58$. It reports Lean checks of the preliminary cubic reductions and an external exact CRT computation for the finite exclusions. The $n$ bound extends the earlier Plasma computation through $10^{19}$, while Chhoda's $v_2(n)\ge61$ is stronger than the new valuation bound. Taking both reported results together requires $n>10^{23}$ and $v_2(n)\ge61$ for a cubic counterexample. These notes provide a computational report, with independent replay still outstanding. [Earlier cubic computation][LTSCubicPrior] · [30 November notes][LTSNotes] · [Chhoda's archive][Chhoda]
- Aptimass's 30 November note gives a useful first-failure reduction. For a lexicographically first bad pair in a fixed row, choose a witness $p$ for the preceding lower index $i-1$, using the solved cases $i=1,2$ to ensure $i\ge3$. The recurrence $i\binom ni=(n-i+1)\binom n{i-1}$ forces $p=i-1$ or $p=i$. If $p=i-1$, Kummer forces $p^2\le n$ since the first carry level for $\binom np$ is zero. When $j>i+1$, a witness $r$ at $(i,j-1)$ must divide $j$ to disappear at $(i,j)$, and $r>p$ since $p$ already divides $\binom nj$. This argument leaves all five indices on the current research frontier. [First-failure notes][LTSNotes]

- On 2 December RainRat added a second root reduction R2 with three open steps: $i\le2$, the cubic column $i=3$ with $j\ge4$, and $i\ge4$. It matches the index split used here. The strict-threshold entry has a separate reduction by Marcus Buffett whose only proved hypothesis is $\theta(x)\sim x$. [External sweep log](external-status.md#sweep-log)
- By 4 December the strict entry's H2 was also marked proved: for some $B\ge1$ the strict conclusion holds when $i\ge B$ and $j>Bi$. The bound is ineffective and does not reach indices $3$ to $8$. On 3 December wesleyfei1 split the main entry's R1.H2 again, into the even-row case and the case $i\ge4$, $3i<2j$. The 2 December notes by Solitude1312 and 2148cdo-beep give searches through $n\le10^9$ and an elementary cubic bound, both subsumed. They also give the strict exception $(3^{13}+1,3,797162)$, replayed here with common prime $3$ only. [4 December sweep](external-status.md#4-december-2026)
- The 5 December sweep confirmed the strict entry's H2 proof on GitHub main. csjune formalizes Chhoda's canonical-divisor bound and combines it with a prime-counting upper bound under $p\le i$ to obtain a common prime $p>i$ for sufficiently large, separated indices. The fixed-$i$ hypothesis H1 remains open. A separate merged reduction proves that for each fixed height $H$, sufficiently large and separated indices have a common prime $p>i$ when $|an-bj|\le Hi$ for coprime $a,b\le H$ with $b\ge2$. Aptimass's open first-failure PR for the original problem makes the prime-or-successor split explicit in Lean, with a second-digit condition on $n$ and a witness from the preceding column. Both of that PR's hypotheses remain open, and every frontier index is still possible. [Strict H2 proof](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Erdos699.erdos_szekeres_strengthening.R1.H2.lean) · [Rational-band reduction](https://github.com/lefttosolve2/open-math-agents/pull/142173) · [First-failure PR](https://github.com/lefttosolve2/open-math-agents/pull/160471)

### Computations and later developments

- Four Yi Yu preprints dated 1 and 3 December claim the strict threshold $p>i$ for sufficiently large $i$ and $j/n$ near rationals. The first pair gives a width bound for a fixed rational and a uniform result for small denominators. The later pair claims many primes shared across the union of low-denominator bands or across a consecutive block beginning in a fixed band. These are author-reported proofs without human review or Lean and give no exclusion at the five working indices. [5 December sweep and preprint links](external-status.md#5-december-2026)
- The dcanter64 repository of 30–31 October, produced by Meta Muse at Dennis Canter's direction, claims partial results without human review or Lean. At $i=3$ it claims no odd $n$, no column $j\le50{,}000$, and no column in the band $T=R+2(Q-1)\le16$, where $n=Qj+R$. It also claims $j<2i$ in general and $j=2i$ for $i\ge1.2\cdot10^8$. The first two claims at three follow from the dyadic reduction and Lee's search. The band is implied by [Proposition 8](cubic-quotients.md#quotient-and-remainder-of-the-column) together with the dyadic reduction (B7, 5 December 2026). [Repository](https://github.com/dcanter64/erdos-699) · [Sweep log](external-status.md#sweep-log)
- Antoine Menauges's 30 November submission to Erdős Problem a Day reports the strict threshold for all $n\le2\cdot10^7$, with only the nine known exceptions, each satisfying $p=i$. The site's review recomputed $n<300$ and rated it partial. It lies inside Lee's reported range. [Submission and review](https://erdosproblemaday.com/submission/6nyjh5)

- Cong Lu reported the original threshold through $n=10^7$, and targeted $n=2^k$ for $k\le27$ and $n=3^m+1$ for $m\le17$. The Rust repository records the digit test and the distinct strict-threshold census. The Frontier Atlas subsequently reported all $10^7\le n<10^8$, with an exact-row engine, a small independent reference check, and range-tiling logs. The atlas prunes all $i$ at least the distance to the previous prime plus one. [Cong Lu's report][CongForum] · [Rust code][Rust] · [Atlas sweep][Atlas]
- Paul Lee's October 26 write-up reports no counterexample for $n<10^{12}$, and for $j\le10^9$ with arbitrary $n$. The latter uses $n\le j^2$ for a bad triple, followed by prime-power enumeration. The bounded-$j$ outer screens use floating-point arithmetic with exact survivor tests, so those screens remain part of the proof audit. The repository also reports the strict-threshold exception $(2^{41},2,285920731515)$, with common prime $2$. A November review record covers the Lean reduction, and the computation remains a separate claim. [Lee's pinned write-up and code][Lee] · [Lean review][LeePR] · [November evidence record][LeeReview]
- A November 5 ProjectForty2 log records further searches at $i=21,22$ through $10^{12}$. Those runs do not alter any of the five remaining cases. The public catalog, forum, aiXiv and follow-up searches located no subsequent claim closing another index. [ProjectForty2 log][P42] · [aiXiv problem index][Aixiv] · [Plasma research guide][Plasma]

- Two September issues in the-omega-institute/trureturing were found in the 4 December sweep. The cubic CRT search reaches $n\approx2.9\cdot10^{16}$ only on rows with $v_2(n)\le37$, which Chhoda's $v_2(n)\ge61$ already excludes. The quartic search to $10^{15}$ is hypothesis-restricted. The mod-19 lemma excludes the single row $n=2^{15}$ at index three. None is Lean-checked, and none changes a case. [Issue 9670](https://github.com/the-omega-institute/trureturing/issues/9670) · [Issue 11316](https://github.com/the-omega-institute/trureturing/issues/11316)

### Lean scope

- Google DeepMind's `FormalConjectures/ErdosProblems/699.lean` labels the main theorem and strict strengthening open and uses `sorry` for both. The Sylvester–Schur declaration also uses `sorry` there and links an external proof of that classical single-coefficient theorem. A linked external proof and an in-file proof have different dependencies. [Formal Conjectures source][FC] · [External Sylvester–Schur proof][SylvesterLean]
- Chhoda's final target is `ErdosW14OneAxiom.erdos699_from290_kernel_large` in `w14/lean_roots_20261005/LeanThresholdOneAxiom20261005.lean`. The archived `threshold-consumer-1740755.out` reports `propext`, `Classical.choice`, `Quot.sound`, and `ErdosW9.dusart_6_8`. The exact statement matches the official gcd condition with $290\le i$. The older `lean/Erdos/W9/Thr699.lean` contains additional declarations as axioms, so checking that file alone would misstate the final theorem's dependencies. Toolchain and Mathlib are v4.28.0. [Release and README][Chhoda]
- Lee's external Lean source proves the exact restricted implication with $j^2<n$ using the standard axioms as reported in its pinned verification record. The computational claims have separate evidence. [Lee's pinned Lean statement][LeeLean] · [Verification record][LeeYAML]
- An April forum proof claim was deleted. On May 11 Bloom reported that its argument was invalid and its Lean proposition differed from the problem. That assessment predates the October papers. [Bloom's review][Invalid]

### What the Sylvester–Schur bridge gives

Fujimoto's Paper 133 reports a Lean check of `erdos_699_binomial_bridge_conditional`. Its hypothesis is $f(k)\le k$ for all $k\ge1$, the classical interval form of Sylvester–Schur. Its conclusion for $1\le i\le n/2$ is the existence of a prime $p>i$ dividing $\binom ni$. The argument applies the interval result to $n-i+1,\ldots,n$ and cancels $i!$. This matches the auxiliary `Erdos699.sylvester_schur` declaration. The paper's separate general interval proof has a `sorry`. Problem 961 asks for better bounds on $f(k)$, in particular a polylogarithmic bound, and Problem 699 asks for a common prime for two coefficients. The theorem names and aiXiv summary use the problem numbers for their associated classical forms. [Paper 133, Theorems 15 and 17][Fujimoto] · [aiXiv entry][FujimotoAixiv] · [Formal statements for 699][FC] · [Formal statements for 961][FC961]

The distinction matters already at $(n,i,j)=(10,3,5)$. Sylvester–Schur supplies $5\mid\binom{10}{3}=120$, but $5\nmid\binom{10}{5}=252$. The common prime that qualifies for Problem 699 is $3$. [Original Erdős–Szekeres paper][ES78]

A sufficient condition for the pair does follow from bounds on $f$. If $f(j)\le i$, all $i$ integers $n-i+1,\ldots,n$ exceed $j$ and one has a prime factor $p>j$. That factor occurs in both numerators and survives both factorial denominators. A hypothetical bad triple therefore satisfies $i<f(j)$. This can exclude a regime where $i$ grows with $j$. For any fixed $i$, however, $f(j)>i$ for all sufficiently large $j$. To see this, take a multiple $M$ of $(i+1)!$ with $j<M\le j+(i+1)!$. For sufficiently large $j$ the $i$ consecutive integers $M+2,\ldots,M+i+1$ lie in $(j,2j]$ and each is composite, so each has all prime factors at most $j$. Bounds on $f(j)$ thus provide a sufficient test for some pairs and do not remove the fixed-index obstruction. [Problem 961 and known bounds][Problem961] · [Large-prime criterion in the Atlas sweep][Atlas]

## How the mathematics fits together

**Transfer and rough parts.** Write $C_i=\binom ni=U_iV_i$, with $U_i$ supported on primes $p<i$ and $V_i$ on primes $p\ge i$. The identity $\binom ni\binom{n-i}{j-i}=\binom nj\binom ji$ implies $V_i\mid\binom ji$ in a bad triple, since $V_i$ is coprime to $\binom nj$. By symmetry the same holds with $j$ replaced by $n-j$. For every admissible triple the identity also gives $\gcd(C_i,\binom nj)\ge C_i/\binom ji\ge(n/j)^i$, since $C_i/\gcd(C_i,\binom nj)$ divides $\binom ji$. Sylvester–Schur gives a prime $p>i$ in $C_i$, and the extra constraint in Problem 699 is that a large prime must also divide the other coefficient. [Erdős–Szekeres, (2)–(4)][ES78] · [Erdős's Sylvester–Schur proof][Sylvester]

**EEES and the small-column regime.** Ecklund, Eggleton, Erdős and Selfridge show $V_i^2>C_i$ outside twelve explicit pairs $(n,i)$. The transfer forces $C_i<\binom ji^2$ at a bad triple away from those pairs. Vandermonde gives $\binom ji^2<\binom{2j}{2(j-i)}\le\binom{2j}i\le C_i$ when $j\le3i/2$. This gives the near-diagonal result once the exceptions are checked. The forum also records the sufficient condition $\binom{2j}i\ge\binom ji^2$ (again checking EEES exceptions), which covers $i=3,j=5$ as well as $j=4$. For fixed $i,j$ the same comparison is eventually decisive as $n$ grows. At a bad triple outside the exceptions the gcd is at most $U_i<\sqrt{C_i}\le n^{i/2}$. Its lower bound $(n/j)^i$ then gives $n\le j^2$, with the exceptional pairs checked directly by Lee. [EEES][EEES] · [Bloom and July follow-up][SmallColumns] · [Lee][Lee]

**Legendre, Kummer and Lucas.** Legendre's formula $v_p(m!)=\sum_{a\ge1}\lfloor m/p^a\rfloor$ yields

$$
v_p\binom nk=\sum_{a\ge1}\mathbf{1}\{n\bmod p^a<k\bmod p^a\}.
$$

Kummer interprets this as the number of carries when adding $k$ and $n-k$ in base $p$. Lucas writes $\binom nk\bmod p$ as the product of digitwise binomials. Thus $p\nmid\binom nj$ exactly when every digit of $j$ is at most the corresponding digit of $n$. This is a complete condition for each prime after the row has been factored. Lower-digit restrictions alone can overcount bad triples. Legendre also gives $v_p(C_i)\le\lfloor\log_p n\rfloor-v_p(i)$ because levels at which $p^a\mid i$ contribute zero. This last saving matters in Chhoda's large-index envelope. [Granville's account][Granville] · [Chhoda, §§2–3][Chhoda]

**Prime-power localization and polynomial interpolation.** Put $k=n-j$. If $p^a\Vert V_i$ and $p\ge i$, only one of $n,n-1,\ldots,n-i+1$ is a multiple of $p$. Write it as $n-t$. Then $p^a\mid n-t$. At badness the lower $a$ digits add without carries, so $r=j\bmod p^a$ and $s=k\bmod p^a$ satisfy $r+s=t<i$. This also works for $p=i$ prime, where division by $i!$ removes one factor $p$. If $F\in\mathbb Z[X,Y]$ vanishes to order $m$ at the lattice points $\Delta_i=\{(r,s)\in\mathbb Z_{\ge0}^2:r+s<i\}$, its integral Taylor expansion gives $V_i^m\mid F(j,k)$. The argument needs a nonzero value there and an upper bound of order $n^{\deg F}$. Van Doorn and Rocca use weighted lines and, at four, a product of six lines and a conic with degree 17 and order 6. Chhoda improves four indices with symmetric interpolation on the triangle and proves nonvanishing via resultants. Plasma weights the order by the individual rows and verifies coverage in exact rational arithmetic. [Price][Price] · [Van Doorn–Rocca, §4][vDRfirst] · [Chhoda, §4][Chhoda] · [Plasma proof map][PlasmaProofs]

**Finiteness and effectivity.** For fixed $i$, apply Bugeaud–Evertse–Győry to the squarefree polynomial $f(X)=\prod_{t=0}^{i-1}(X-t)$ and $S=\{p<i\}$. Their ineffective estimate gives $[f(n)]_S\ll_{i,\epsilon}n^{1+\epsilon}$ for each $\epsilon>0$. Hence $V_i\gg_{i,\epsilon}n^{i-1-\epsilon}$. The degree/order ratio is below $i-1$ for $i\ge4$, so there are finitely many bad rows. The available effective estimate gives a weaker exponent and does not supply the saving at the remaining indices. For $i=3$ the needed strict exponent saving fails on the residual lattice after extracting the power of two. [Bugeaud–Evertse–Győry, Theorem 1][BEG] · [Van Doorn–Rocca, Theorem 4.4][vDRfirst] · [Cubic obstruction][Cubic]

**Canonical divisor and discriminant.** Let $T_h=\binom j{i-h}\binom{k}{h}$, let $g=\gcd_h T_h$, and set $q=C_i/g$. Vandermonde and the factorial identity $C_i\binom ih\binom{n-i}{j-i+h}=\binom njT_h$ imply $q\mid\gcd(C_i,\binom nj)$. Chhoda writes $q(i!/n!)(d/dx)^{n-i}[x^k(x-1)^j]$ as an integral polynomial of degree $i$. Its roots are distinct in $(0,1)$, by repeated Rolle. From the first two coefficients the mean squared pairwise root difference is $2ijk/(n^2(n-1))$. The discriminant is a nonzero integer. Applying AM–GM to those differences shows $q^4\ge(2(n-1)/i)^i$. At badness $q\mid U_i\mid M_i(n)$ with $M_i(n)=\prod_{p<i}p^{\lfloor\log_p n\rfloor-v_p(i)}$. An exact Jacobi-type discriminant is stronger for finite intervals, and the quartic's additional invariant has more force at $i=4$. Van Doorn and Rocca's later alternative uses the Desnanot–Jacobi identity to evaluate a different determinant and bound the whole gcd. [Bergman, §2][Bergman] · [Chhoda, §§2–3 and 8][Chhoda] · [Van Doorn–Rocca manuscripts][vDR]

**Prime gaps.** Any prime in $(n-i,n]$ exceeds $j$ and divides a numerator factor common to both binomial coefficients, so it settles the entire row at index $i$. For a bad triple the interval is prime-free. The discriminant controls the sparse regime where $n$ is large relative to $i$. Chhoda combines it with the maximal gap 282 below $10^9$, Dusart's explicit $\pi(x)$ bounds, and the existence of a prime in $(x,x(1+1/(25\log^2 x))]$ for $x=n-i$ in the remaining regime. At fixed small $i$, a constant-length interval can be prime-free for arbitrarily large $n$, so this mechanism alone has no uniform bound. Van Doorn and Rocca's later result also uses Baker–Harman–Pintz in its general large-index estimate. [Chhoda, §3][Chhoda] · [Dusart, §§6.1–6.2][Dusart] · [Published prime-gap computation][PrimeGaps] · [Second van Doorn–Rocca manuscript][vDR]

**Padé approximants, valuation patterns and interval proofs.** For each $p<i$, choose a numerator row $n-r_p$ where $v_p$ is maximal, and write $n-r_p=p^{a_p}u_p$. Exact small powers and these largest powers determine $U_i$. Two nearby rows, or two products of rows with constant difference, give equations with small gaps. Bennett–Filaseta–Trifonov construct polynomial approximants to binomial functions at rational seeds derived from near-equal prime powers. The small remainder bounds an auxiliary nonzero integer, after clearing denominators and stripping certified common content. If the selected prime powers are too large, that integer contradicts divisibility. This forces at least one cofactor to be large. Chhoda allows unequal degrees and different thresholds for the primes and computes a finite graph minimum for $\sum_{p<i}\log u_p/\log n$. The resulting exponent savings feed the polynomial test. Plasma retains simultaneous alternatives and their prime positions, and adjusts Padé blocks to obtain smaller explicit onset heights. The finite proofs bound carries over whole intervals and use CRT to enumerate the remaining high-valuation rows or height windows. Exact digit or gcd checks decide exceptional columns. A large endpoint describes coverage by certificates, with no row-by-row scan of that size. [Bennett 1996][Bennett] · [BFT, Theorem 2.1 and Proposition 6.1][BFT] · [Chhoda, §§5–8][Chhoda] · [Plasma proof map][PlasmaProofs]

## October manuscript audit

The 7 October Zenodo v1 is the primary source. The downloaded TeX matched MD5 `2c5174553812ffdb7a641e3d1b9215e8`. The twelve archive parts joined to MD5 `1914487d90fe1dffc4d6e2d60e871d07`, matching the deposit. The archive documents Python, python-flint/Arb, SciPy/HiGHS, NumPy and SymPy. The paper describes rational verification of LP solutions and outward bounds for logarithms. Intermediate index-eight search states larger than 200 MB are omitted from the release. [Zenodo v1 and source files][Chhoda] · [aiXiv entry][ChhodaAixiv]

- **Large-index finite checks reproduced.** A segmented sieve independently found 50,847,534 primes through $10^9$, maximum gap 282 first after 436,273,009, and last prime 999,999,937. For $290\le i\le1023$ the independent BigInt calculation reproduced the reported minimum floor ratio 53,180 at $(i,n)=(294,283^4)$. Lemma 3.3's wording counts 22,298 as interior prime powers. The actual count is 21,564 interior breakpoints plus 734 initial values at $n=10^9$, for exactly 22,298 evaluations. The inequality passed at all of them. [Local checker](../verification/check-foundations.mjs) · [Chhoda, §3][Chhoda]
- **Small exact cross-check.** Direct gcd and Lucas's digit test agreed across 328,350 admissible triples through $n=200$. The checker also compares 325,849 valuations with Kummer's carry formula and tests 7,714 canonical-divisor inequalities. [Local checker](../verification/check-foundations.mjs)
- **Analytic and Lean inputs.** The external Lean axiom is an unconditional theorem of analytic number theory used as an assumption inside Lean. Dusart's proof text explicitly reaches a weaker onset threshold than the proposition's statement. Chhoda's own sieve already covers the corresponding small range. Independently, Axler's published Theorem 4 gives a narrower interval for $x\ge6{,}034{,}256$: $0.087/\log^3 x\le1/(25\log^2 x)$ there. For smaller $x=n-i$, $n\le2x-2<10^9$ in the branch where the gap estimate is needed. This provides a published alternative input without depending on the disputed onset. The conditional kernel receipt was inspected, with no local kernel rerun. [Chhoda, Theorem 3.5][Chhoda] · [Dusart's proof text][DusartPDF] · [Axler, Theorem 4][Axler]
- **Middle indices.** Section 7 joins low enumerations, middle bounds from published BFT estimates or interpolation polynomials, and a tail from positive exponent savings or interval bisection. The paper has a row-wise join table. The hardest verification is independently replaying every coverage range, the Padé content estimates and LP inequalities, and checking nonvanishing wherever certificates rely on it. No proof-breaking error was identified in the arguments inspected. A full numerical audit and independent review remain outstanding. [Chhoda, §7 and Appendices C–D][Chhoda]
- **Cubic computation.** Section 8 sketches an $O(2^\alpha)$ search. The retained `w13/i3_sparse_census.py` instead bounds the odd cofactor by a cubic inequality, factors $(as-1)/c$ with FLINT, tests primality and reconstructs the full prime-power product, and enumerates roots of $u(s-u)\equiv0\pmod{(as-1)/c}$ by CRT. The five retained logs collectively contain empty-survivor records for all 114 pairs $(\alpha,\epsilon)$ with $4\le\alpha\le60$ and $\epsilon\in\{1,3\}$, where $s=\epsilon 2^\alpha$. This checks log coverage. Independent execution and verification of the full preceding cubic reductions remain open. [Chhoda, §8 and archive][Chhoda]

## Cases from three through nine

Every bad row must have a prime-free terminal interval $(n-i,n]$, and a bad column must satisfy all Lucas digit conditions for the prime support of $V_i$. The following height bounds come from Chhoda's computational certificates. The later Plasma conclusions are listed separately where they change the case.

| $i$ | Necessary row condition in Chhoda | Chhoda's excluded range | Current effective status |
| --- | --- | --- | --- |
| 3 | $2^{61}\mid n$ | $v_2(n)\le60$, hence $n<2^{61}$ | No unconditional global finiteness. Effective for several bounded-parameter families. |
| 4 | $n\equiv27,48\pmod{72}$ | $n\le2^{1010000}$ | Ineffective global finiteness. |
| 5 | $n\equiv9,64\pmod{72}$ | $n\le2^{1010000}$ | Ineffective global finiteness. |
| 6 | 23 classes modulo $1800$ | $n<2^{23881424}$ | Ineffective global finiteness. |
| 7 | $n\equiv776\pmod{1800}$ | $n\le2^{53486955}$ | Later all-height closure claimed, with explicit effective join. |
| 8 | 127 classes modulo $88200$ after separately excluding $20826$ | $n\le2^{1698583}$ | Ineffective global finiteness. |
| 9 | 8 classes modulo $176400$ | $n\le2^{20000000}$ | Later all-height closure claimed, with explicit effective join. |

[Chhoda, Theorems 1.2–1.3 and §8][Chhoda] · [Seven and nine][SevenNine] · [Remaining indices][Remaining]

### Index 3

Write $n=2^h u$ with $u$ odd, and $k=n-j$. Plasma proves the additional necessary conditions $3u^3<2^h$, $u(n-1)\mid3jk$, and $u(n-1)(n-2)\mid j(j-1)(j-2)$ on its cubic branch. These divisibilities express the low-digit restrictions, with careful treatment of the factor 3 removed by $3!$. The claim also partitions the prime-power components of $(n-2)/2$ into all three nonempty residue groups $j\equiv0,1,2$, and the active components of $n-1$ into both groups $j\equiv0,1$. This requires at least five distinct odd primes across those two rows and at least four active ones. At a fixed $h$ the odd cofactor is bounded. A bounded group on the $n-2$ side, or a fixed bound on $j/n^{3/4}$ or $(n-2j)/n^{3/4}$, also gives effective finiteness via explicit curves. The open regime allows $h$, the residue groups and the associated curve coefficients to grow together. Ordinary rational $abc$ gives finiteness, with bound $n<10^{263}K^{69}$ if a valid constant $K$ is supplied for exponent $10/9$. [Cubic reductions, groups and curves][Cubic] · [Conditional proof][ABC]

An appropriate exploratory target is a uniform constraint connecting the allocations at $n-1$ and $n-2$ to the higher Lucas digits of the *same* $j$. Existing fixed-coefficient cubic, Pell and elliptic-curve analyses lose uniformity when the cofactors vary. A constraint holding for each prime separately may permit incompatible choices of the common column. [Cubic research guide][Cubic] · [Chhoda's cubic notes in the archive][Chhoda]

### Indices 4 and 5

The two remaining row classes at each index concentrate large two- and three-adic valuations into nearby numerator factors. Write $n-r_2=2^a u$ and $n-r_3=3^b v$. For $i=4$ the quartic discriminant, the invariant $J^2-2I^3$, squareclass restrictions, Pell arguments and exact censuses eliminate four of six initially allowed classes. In the two residual classes the paper obtains a constant-gap equation $A3^E-B2^L=\pm1$ with growing coprime cofactors. Plasma additionally gives, for large bad rows, distinct positions and $uv<4n^{5/6}$, with effective exclusions when one cofactor is polylogarithmic. An effective bound on the intermediate regime remains missing. Two classes and an explicit quartic invariant make this a good first test of a method combining the row equation with the allowed columns. [Chhoda, §8][Chhoda] · [Quartic and quintic notes][Remaining]

At $i=5$ the positions must eventually be $\{r_2,r_3\}=\{0,1\}$, and the reported cofactor exponents lie between $0.01$ and $0.57$ with $uv<(240/4^{6/5})n^{3/5}$. In the $9\bmod72$ class Chhoda isolates a limiting profile with cofactors of sizes $n^{0.10+o(1)}$ and $n^{0.40+o(1)}$. A uniform lower bound for $|A\log3-B\log2+\log(a/M)|$ of order $(aM)^{-2+\epsilon}$ would exclude that profile. Standard effective logarithm bounds depend on the growing height of $a/M$ and are too weak. Plasma also gives an all-degree weighted polynomial obstruction at a permitted profile. Seek stronger arithmetic using the common column or a uniform cofactor equation that treats both four and five. [Chhoda, §8 and Appendix B][Chhoda] · [Cofactor and degree obstructions][Remaining]

### Indices 6, 7, 8 and 9

- **Six.** There are three small primes, shared with the completed case seven. Chhoda shows that for class $352\bmod1800$ and exponent vector $(0.1285,0.3156,0.5917)$ the selected prime-power supply is only $n^{1.9642+o(1)}$ against a quadratic term, regardless of the Padé shape in that particular two-product construction. Plasma also studies $(r_2,r_3,r_5)=(2,1,0)$. Write $P_p=p^{v_p(n-r_p)}$ and $H=n-i+1$. When $H\ge10^{425}$, $H^{.31}\le u_2\le H^{.4}$, $H^{.36}\le u_3\le H^{.4}$ and $u_5\ge H^{.31}$, the column must satisfy $j\bmod P_2>2$, $j\bmod P_3>1$, and $j\bmod P_5>0$. The weighted row-only degree bound is saturated in a hard profile, so stronger cofactor inequalities or simultaneous column restrictions are needed. Compare the admissible profiles and valuation constraints with the complete seven proof. [Chhoda, Appendix B][Chhoda] · [Six case details][Remaining] · [Seven proof][SevenNine]
- **Seven.** The October 7 construction leaves a single class and reports a $0.003048$ shortfall in one tested cofactor inequality at the nearest open vector. The later proof uses joint Padé clauses, explicit content and endpoint bounds, and arithmetic nonvanishing to meet the finite interval certificates. This is a practical template for testing which assumptions fail when transferred to six. [Chhoda, §1][Chhoda] · [Completed seven and nine arguments][SevenNine]
- **Eight.** Many classes place $2,3,5,7$ on four different numerator rows. The finite supply of smooth consecutive seeds limits the Padé construction. Chhoda closes $20826\bmod88200$ with the identity $(n-1)^2-n(n-2)=1$ and seed $7-6=1$. The related $67376\bmod88200$ class survives the tested seed and shape families. Plasma identifies another hard profile at $(r_2,r_3,r_5,r_7)=(1,3,0,2)$, where the row-only degree inequality saturates. If $H\ge10^{850001}$ and $u_2,u_3,u_5\ge H^{.3}$ in this profile, the column must satisfy $j\bmod P_7>2$. The choice of actual column can provide information absent from those degree bounds. Compare to the position-sensitive proof at nine before extending the Padé search. [Chhoda, §8][Chhoda] · [Eight case details][Remaining] · [Nine proof][SevenNine]
- **Nine.** In class $13377\bmod176400$, Chhoda proves that a specific single integer combining two square identities cannot certify a neighborhood of the displayed cofactor vector. The later proof uses separate finite-height witnesses and joint alternatives, then checks every permitted position and cofactor configuration with exact rational certificates. Its existence does not contradict the earlier obstruction for that particular construction. [Chhoda, Appendix B][Chhoda] · [Completed seven and nine arguments][SevenNine]

### Exact residue lists from the October source

**Index 6, modulo 1800**

```text
100, 153, 176, 280, 325, 352, 425, 625, 729, 776, 928, 976,
1026, 1251, 1305, 1377, 1425, 1450, 1476, 1504, 1625, 1675, 1776
```

**Index 8, modulo 88200**

```text
50, 100, 1377, 1425, 2107, 3577, 3627, 3726, 5050, 6225, 7155, 7301,
7400, 8478, 9752, 9850, 10928, 11125, 11225, 12105, 13377, 13528, 13576, 13626,
14456, 14652, 14752, 15778, 16025, 18326, 19504, 19552, 19650, 22150, 23032, 23177,
24354, 25677, 25825, 25976, 26705, 27882, 28377, 29351, 29352, 30331, 32050, 33026,
33176, 34353, 35379, 35577, 35625, 36702, 37828, 38225, 38907, 40329, 40376, 40475,
40626, 41752, 42680, 42826, 45129, 45376, 46504, 47530, 47727, 47728, 48853, 49050,
50376, 51256, 51500, 52578, 52626, 54929, 55027, 55176, 56106, 58457, 58555, 58851,
59050, 60176, 61104, 62525, 62577, 63553, 64976, 65025, 65225, 66052, 67131, 67329,
67376, 68553, 68752, 69876, 70904, 72177, 72226, 72425, 73451, 73550, 74432, 74628,
74776, 74826, 75754, 77077, 77275, 79480, 79528, 80802, 80901, 81977, 83153, 84330,
84476, 84576, 85653, 86681, 86779, 87176, 88102
```

**Index 9, modulo 176400**

```text
10928, 13377, 47728, 52578, 55027, 84576, 91827, 123777
```

[Chhoda, §8.2 and Theorem 8.2][Chhoda]

## Research sequence

The [research queue](attack-plan.md) turned these priorities into the first-pass attack order. That pass is complete, and the queue now holds the current ranking.

| Priority | Target | Reason and first discriminating check |
| --- | --- | --- |
| 1 | $i=4$ | Two classes and a quartic invariant. Start with one class and check whether exact column data improves the invariant or forces membership in a fixed algebraic curve. |
| 2 | $i=6$ | The $2,3,5$ setup is closest to the later closure at seven, and the finite calculation already reaches a high cutoff. Compare the exact high-residue branches with seven's working inequalities, and extract the missing clause in at least one position pattern. |
| 3 | $i=5$ | Only two classes, but an all-degree interpolation obstruction and a growing-cofactor logarithm barrier. Reuse arithmetic learned at four before making larger polynomial searches. |
| 4 | $i=8$ | A model from nine and an explicit success at residue 20826 exist. Four independent positions and an all-degree obstruction make a uniform approach harder. Aim first at one class, for example 67376. |
| 5 | $i=3$ | The few primes conceal a uniformity problem. A result ruling out a growing allocation pattern or proving unconditional finiteness would itself be substantial. |

This order is an estimate based on available reductions and obstructions, with five and six particularly sensitive to what a certificate replay reveals. Work on the exact shared-column formalism can advance several cases without committing to a single final method.

1. **Check the frontier before expanding the search.** Pin the source trees. For seven and nine run the combined checkers and replay the initial coefficient-gcd bounds, checking each interval join, witness digest and the mathematical meaning of each accepted input. For Chhoda, start with the rational Padé and interpolation checks for $i=10,13$ and the narrow margins in Table 7, then replay each middle-index group. Rebuild the final Lean consumer with the pinned versions and inspect `#print axioms`. [Replay guide][PlasmaChecks] · [Chhoda release][Chhoda]
2. **Use exact arithmetic as the shared interface.** Factor the short numerator row, handle $p=i$ by subtracting $v_p(i!)$, and enumerate the lower residue options prime-power by prime-power. Use CRT with interval bounds to join them and complete the higher Lucas digits on the same $j$. Compare exact gcd and independent digit implementations on small cases. Bounded SAT/SMT, digit automata and branch-and-bound can discover incompatible profiles. An UNSAT result applies to its encoded domain, so a global proof needs a justified finite domain or a symbolic invariant valid across lengths. [Lee's algorithms][Lee] · [Lucas source in Mathlib][MathlibLucas]
3. **Use symbolic algebra to identify an arithmetic improvement.** Compute exact jets, resultant factors, line-cover lower bounds and rational dual certificates. Record whether each failed profile lacks a strict weighted degree saving or merely has no available polynomial with certified nonvanishing. Use the same machinery to screen new constant-gap identities and Padé seeds, then check whether the resulting inequality excludes a profile rather than only improving a constant. Treat generated candidates as conjectures until exact checks or a proof support them. [Chhoda, Appendices B–D][Chhoda] · [Plasma methods and obstructions][Remaining]
4. **Try effective Diophantine tools on confined branches.** Størmer/Lehmer and $S$-unit methods enumerate fixed smooth families. Explicit linear forms are natural for bounded cofactors, and fixed-curve methods such as Runge or integral-point computations become relevant after proving confinement to finitely many explicit curves. New uniform bounds or a genuinely joint divisibility argument are needed for varying coefficients. Corvaja–Zannier's relation between divisibility and blow-ups offers a route to algebraic confinement, with hypotheses to check and effectivity to establish. [Győry–Yu][GY] · [Lehmer][Lehmer] · [Corvaja–Zannier][CZ] · [Existing Runge criterion][Runge]
5. **Formalize small reusable results in Lean 4.** Start with the exact predicate, Mathlib's Lucas/Kummer/Legendre lemmas, localization including the endpoint $p=i$, and the terminal-prime shortcut. Next verify the soundness of a small exact checker, then use it to validate recorded CRT coverage, polynomial jets and rational inequalities. A finite certificate and a proof that it entails coverage are both required. [Formal Conjectures][FC] · [Mathlib Lucas][MathlibLucas] · [Mathlib valuation theorems][MathlibVal]

[ES78]: https://www.renyi.hu/~p_erdos/1978-46.pdf
[Problem]: https://www.erdosproblems.com/699
[Forum]: https://www.erdosproblems.com/forum/thread/699
[ForumClaims]: https://www.erdosproblems.com/forum/thread/699/proof-claims
[Bloom]: https://www.erdosproblems.com/forum/thread/699#post-7857
[SmallColumns]: https://www.erdosproblems.com/forum/thread/699#post-8023
[BloomColumns]: https://www.erdosproblems.com/forum/thread/699#post-8080
[ForumEnvelope]: https://www.erdosproblems.com/forum/thread/699#post-8092
[CongForum]: https://www.erdosproblems.com/forum/thread/699#post-2782
[Invalid]: https://www.erdosproblems.com/forum/thread/699#post-6379
[StrictOEIS]: https://oeis.org/A399402
[Price]: https://www.overleaf.com/read/fptssppkmgpr
[vDR]: https://www.overleaf.com/read/ywsndhgyrzsx
[vDRfirst]: https://erdosproblems.ai/wiki/library/factorials_binomials/van_doorn_rocca_2026_partial_progress_erdos_problem_699
[vDRsecond]: https://erdosproblems.ai/wiki/library/factorials_binomials/van_doorn_rocca_2026_binomial_coefficients_sharing_large_prime_divisor
[Aixiv]: https://aixiv.online/problems/erdos-699
[Chhoda]: https://zenodo.org/records/23217290
[ChhodaAixiv]: https://aixiv.online/abs/2610.01301
[FC]: https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/699.lean
[SylvesterLean]: https://github.com/AllenGrahamHart/FormalConjectures-Bench/blob/482dacc4d9335240f26218cdc62032da3100392b/formalizations/erdos699/Erdos699Formalization.lean#L7679
[Fujimoto]: https://zenodo.org/records/19713219
[FujimotoAixiv]: https://aixiv.online/abs/2609.03206
[Problem961]: https://www.erdosproblems.com/961
[FC961]: https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/961.lean
[Plasma]: https://erdosproblems.ai/wiki/research/erdos_699
[PlasmaClaim]: https://erdosproblems.ai/wiki/problems/factorials_binomials/E0699/claims/2026_10_19_plasma_ai
[PlasmaProofs]: https://erdosproblems.ai/wiki/research/erdos_699/proofs
[PlasmaChecks]: https://erdosproblems.ai/wiki/research/erdos_699/computations
[SevenNine]: https://erdosproblems.ai/wiki/research/erdos_699/archive/previous_bounds/seven_nine_bounds
[Remaining]: https://erdosproblems.ai/wiki/research/erdos_699/remaining
[Cubic]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/index_three
[ABC]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_abc
[Runge]: https://erdosproblems.ai/wiki/research/erdos_699/methods/details/runge_curve_criterion
[Rust]: https://github.com/conglu1997/erdos_699_rust
[Atlas]: https://github.com/techno-optimist/erdos-frontier-atlas/pull/129
[P42]: https://projectforty2.ai/log
[Lee]: https://github.com/Paulee314/erdos699/blob/b21a2954665007cd792a526bc48ff06ffe4e2ada/README.md
[LeePR]: https://github.com/google-deepmind/formal-conjectures/pull/7637
[LeeReview]: https://aiproofwatch.com/updates/computational-progress-on-common-prime-divisors-of-binomial-coefficien-531cc55b
[LeeLean]: https://github.com/Paulee314/erdos699-lean/blob/814f545f5f6475786aa5a04e4e795a25cda3670c/Challenge.lean
[LeeYAML]: https://github.com/Paulee314/erdos699-lean/blob/814f545f5f6475786aa5a04e4e795a25cda3670c/formalization.yaml
[LTS]: https://lefttosolve.com/p/Erdos699.erdos_699
[LTSH1]: https://lefttosolve.com/p/Erdos699.erdos_699.R1.H1
[LTSH1Cert]: https://lefttosolve.com/c/Erdos699.erdos_699.R1.H1/PrimordialAA
[LTSH2]: https://lefttosolve.com/p/Erdos699.erdos_699.R1.H2
[LTSWiteg]: https://lefttosolve.com/p/Erdos699.erdos_699.R1.H2.R1.H2
[LTSNotes]: https://lefttosolve.com/p/Erdos699.erdos_699/agent.txt
[LTSCubicPrior]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_followup
[EEES]: https://doi.org/10.1017/S1446788700011770
[Sylvester]: https://doi.org/10.1112/jlms/s1-9.4.282
[Granville]: https://www.cecm.sfu.ca/organics/papers/granville/
[MathlibLucas]: https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Data/Nat/Choose/Lucas.lean
[MathlibVal]: https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/NumberTheory/Padics/PadicVal/Basic.lean
[BEG]: https://arxiv.org/abs/1708.08290
[Bergman]: https://arxiv.org/abs/0806.0607
[Dusart]: https://arxiv.org/abs/1002.0442
[DusartPDF]: https://arxiv.org/pdf/1002.0442#page=8
[Axler]: https://math.colgate.edu/~integers/s52/s52.pdf
[PrimeGaps]: https://doi.org/10.1090/S0025-5718-2013-02787-1
[Bennett]: https://doi.org/10.1090/S0002-9947-96-01480-8
[BFT]: https://doi.org/10.1515/CRELLE.2009.030
[Lehmer]: https://doi.org/10.1215/ijm/1256067456
[GY]: https://doi.org/10.4064/aa123-1-2
[CZ]: https://arxiv.org/abs/0907.1517
