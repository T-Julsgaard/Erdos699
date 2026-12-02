# Research queue for Erdős Problem 699

This file decides what the next session works on. Check the status table, take the item marked **Now**, and start with its first calculation. Agents may change the queue within the [rules below](#changing-the-queue), and every change gets a dated line in the [change log](#change-log). Last full review: 2 December 2026.

## Goal and what counts as progress

The goal is to settle the problem. Either prove that every admissible triple $1\le i<j\le n/2$ has a common prime divisor $p\ge i$, or exhibit a triple that has none. The working frontier is $\{3,4,5,6,8\}$. It relies on Chhoda's results for $i\ge10$ and on the claimed closures at seven and nine. See the [Phase 1 record](phase-1.md#status-and-evidence) for the evidence behind each input.

- **A proof step** eliminates a defined residue or valuation branch at all heights, or gives an explicit stopping bound and a viable way to check the residual range. Keep the two obligations visible. Ineffective finiteness establishes a structural result and gives no stopping rule for a search.
- **A computational result** gives an exact input domain, a checkable coverage argument and enough information to replay it. Directed interval arithmetic and rational certificates can validate discovered inequalities. A sample or a bounded solver run is evidence about its stated domain.
- **A failed approach** should leave something reusable, such as a realizable low-digit example, a relaxation that admits a specific profile, an all-degree lower bound, or a height gap between an analytic theorem and a finite certificate. Note which hypotheses produced the obstruction.

## Status by index

As of 2 December 2026. "Elsewhere" lists the strongest outside result and its evidence level. "Here" lists what this repository has proved or replayed.

| Scope | Established elsewhere | Established here | Main open gap |
| --- | --- | --- | --- |
| $i=1,2$; $j\le3i/2$; $n=2j$ | Elementary for $i\le2$. Price's near-diagonal and central cases, accepted by Bloom. | — | Closed. |
| $i\ge290$ | Chhoda's analytic proof with two finite checks. Lean receipt with one analytic axiom (Dusart). | Both finite checks replayed. | Fresh Lean build. |
| $10\le i\le289$ | Chhoda's computer-assisted claim. Plasma gives a second route. | — | Full certificate replay. |
| $i=7,9$ | Plasma's all-height claims of 19 October, pending review. | One rational leaf at seven replayed. | Independent replay (V1). |
| $i=8$ | 127 classes modulo 88200. A bad row needs $n>2^{1698583}$. Ineffective finiteness. | Certificate for $20826$ replayed. 26 of the 58 open boxes at $67376$ need $e_2\ge.0499$. Overlap bound in the pattern $(1,3,0,2)$. [Octic note](octic-classes.md) | The other 32 boxes, the hard pattern, and any effective bound. |
| $i=6$ | 23 classes modulo 1800. A bad row needs $n\ge2^{23881424}$. Ineffective finiteness. | Seventh-row column bound at $(2,1,0)$. Lines and conics cannot improve it. [Six-seven bridge](six-seven-bridge.md) | Effective exclusion of the growing inverse configurations. |
| $i=5$ | Classes $9,64\bmod72$. A bad row needs $n>2^{1010000}$. Ineffective finiteness. | Exact symmetric low-label system. A quotient-digit family is excluded at large heights. All-degree obstruction at class nine. [Quintic note](quintic-columns.md) | Growing cofactors, where linear forms in logarithms are too weak. |
| $i=4$ | Classes $27,48\bmod72$. A bad row needs $n>2^{1010000}$. Ineffective finiteness. | Exact column model. Classes with $u=1$ or $v=1$ excluded at every height. [Quartic columns](quartic-columns.md) · [Power pairs](quartic-power-pairs.md) · [Invariants](canonical-blocks.md) | The intermediate regime, for example $u\sim n^{1/10},\ v\sim n^{3/10}$. |
| $i=3$ | $n=2^hu$ with $h\ge61$ (Chhoda) and $3u^3<2^h$. A reported search gives $n>10^{23}$, not replayed. Finiteness only under $abc$. | $C_0,C_2\ge11$ and $C_1\ge23$ at every height. Outer allocation product $m\ge\max(99,2\sqrt u+1)$ on twice-square rows. Two-adic order bounds (19), (20). Bounded gaps reduce to Thue equations. Monomial barrier (21). [Cubic note](cubic-quotients.md) | Unconditional finiteness. The regime with growing gaps $h-6t,\ h-3s$ and growing allocations. |

At $4,5,6,8$ finiteness is known but not effective. The bounded exclusions there are astronomically high, so any effective bound below them closes an index once the bounded computation is verified. At $3$, finiteness itself is open.

## Active queue

Each item gives the reason for its rank, the first calculation, a checkpoint that counts as done, and a stop rule. Work on **Now** unless it is blocked. If it is blocked, record why and take the first **Next** item.

### Now

**A1. Index 3: uniform control of the two-adic threshold families.** Started 2 December 2026. Budget: three sessions to the checkpoint.

- **Why now.** The open cubic regime is the one where the equations (24) and (25) have growing gaps $h-6t$ and $h-3s$. Each fixed gap leaves finitely many Thue equations, and the [monomial barrier](cubic-quotients.md#the-unshifted-monomial-threshold-at-every-degree) shows that degree arguments alone cannot do better. The missing ingredient is an inequality that holds uniformly in the gap. A candidate appeared during the queue refresh (lead below). The dyadic rows $n=2^h$, where $u=1$ and $c=2^{h-6t}$, are the cleanest test family. Several all-height results already have $u=1$ branches. Index 3 is also the only frontier case without even ineffective finiteness.
- **Lead (2 December, checked numerically, not yet in the notes).** In (24) put $q=2wr_0/(c\lambda^3)$, which is below $1/2$ by (23), and $x_0=c\lambda^2/(2w)-r_0/\lambda$. Assume $wr_0G^3>\lambda^3$, which holds whenever $t\ge1$. Then $N=2w\lambda B-G(c\lambda^3-2wr_0)$ is a positive integer, and
  $$N\le\frac{8(wr_0)^3G}{c^2\lambda^6(1-3q+3q^2)}\le\frac{32(wr_0)^3G}{c^2\lambda^6},\qquad\text{hence}\qquad (wr_0)^3\ge\frac{c^2\lambda^6}{32G}=\frac{\lambda^6n^2}{32G^7}.$$
  Sketch: divide (24) by $G^3$ and write $f(x)$ for its left side, with $x=B/G$. Then $f(x_0)=-2wr_0^3/\lambda^3$, which is below $f(B/G)=-2r_0^2/G^3$. On $[x_0,\infty)$, $f$ is convex because $x_0>c\lambda^2/(6w)$. Also $f'(x_0)=\frac{c^2\lambda^4}{2w}(1-3q+3q^2)>0$, so $B/G-x_0\le(2wr_0^3/\lambda^3)/f'(x_0)$. $N$ is an integer because $Gc=n/G^2$ and $h>4t$. An exact BigInt check of the analytic inequality on 11,737 random parameter sets satisfying (23) found no violation. The largest ratio to the right-hand bound was $0.59$. That check was a scratch run, not a repository checker.
- **First calculation.**
  1. Write the lead as a lemma in the [cubic note](cubic-quotients.md#effective-finiteness-near-the-two-adic-thresholds). Check each step, add an exact test to the cubic checker, and confirm it on actual columns from the bounded replay.
  2. Derive the analogous lemma for the shifted equation (25), expanding around the large root of $2r_1B^3+\lambda c_1T^2B=c_1w_1T^3$.
  3. Combine both lower bounds with (22), (23) and the factors of $r_0,w$ already identified there. For $u=1$, tabulate which sectors of $(h-6t,\ h-3s,\ t,\ s)$ survive.
- **Optional accelerator.** Modulo $2^{\delta+2t}$, (24) gives $wB^3\equiv-r_0^2\pmod{2^{\delta+2t-1}}$, and (23) gives $B<\lambda^2u2^{\delta+2t-1}/w$. So $B$ is fixed by the two-adic cube root of $-r_0^2/w$ up to $\lambda^2u/w$ lifts. This is the equation read modulo a power of two, so it adds speed but no new information. It generalizes the $4G\mid B^3+1$ step at $\delta=3$.
- **Done when.** Either (a) dyadic rows are excluded at every height in a sector with unbounded gap, or (b) a written residual map for $u=1$ labels every sector as closed, finite for each parameter, or open, with the surviving relaxed profile stated as exact inequalities.
- **Stop when.** Three sessions pass without the checkpoint, or the lead turns out to follow from (22) and (23) with nothing new. Then record the obstruction in the cubic note and promote A2.

### Next

**A2. Index 4: transfer the cubic two-adic column machinery to class $48\bmod72$.** Budget: two sessions.

- **Why.** At index three the [positive polynomial](cubic-quotients.md#a-positive-polynomial-bounds-the-two-adic-column-order) turned the two-adic order of the column into a size bound. Its sharp cases then gave fixed Thue equations. Index four is the other two-class case with an explicit row equation, $2^au-3^bv=1$ in this class. Its intermediate regime survives every size inequality found so far, so a column-order bound would be new information there.
- **First calculation.** With $n/3=2^au$ and $t=v_2(j)$, look for a positive polynomial in $H,n$ that vanishes to high order at the low-label points of rows one to three. Its leading terms should have distinct two-adic orders, as $Q$ does at index three. Compare the resulting bound with (3) in the [power-pair note](quartic-power-pairs.md) at $u\sim n^{1/10},\ v\sim n^{3/10}$.
- **Done when.** A proved inequality involving $2^t$ excludes part of that profile, or an argument shows that no such polynomial exists at the quartic points, such as an analogue of the monomial barrier.
- **Stop when.** Two sessions pass without either outcome.

**V1. Independent replay of the claimed closures at seven and nine.** Budget: one session per index.

- **Why.** The five-index frontier rests on Plasma's 19 October claims, which are pending review. An independent replay protects the rest of the work and is a useful contribution in its own right.
- **First calculation.** From the pinned revision `6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d`, run the documented quick mode for index seven. Then run the full witness regeneration if the runtime allows. Record commands, runtime, digests and output. Repeat for index nine. [Replay guide](https://erdosproblems.ai/wiki/research/erdos_699/computations) · [Claim](https://erdosproblems.ai/wiki/problems/factorials_binomials/E0699/claims/2026_10_19_plasma_ai)
- **Done when.** A replay note covers both indices and reports any discrepancy.
- **Stop when.** The replay needs resources beyond this machine. Record what was checked and park the rest.

### Quick tasks

Do these alongside the main item when they fit in part of a session.

- **Q1. Complete allocation product 99.** The capped check at $m=99$ left one hard progression, and a separate probe found witnesses at every state of its 19,032,486-state orbit. Integrate that probe into the [allocation checker](../verification/check-cubic-outer-allocations.mjs) or a separate checker, and complete the other $m=99$ parameter choices. Done when the replay passes and the [cubic note](cubic-quotients.md#replay-for-larger-fixed-allocation-products) states $m\ge\max(101,2\sqrt u+1)$.

### Backlog

These items are ready to start, in rank order. Promote one when an item above finishes or stops.

1. **B1. Cubic middle group of order $n^{1/3}$.** Use the four separate bounds in (22) and the paired column factorizations. Look for a constraint on $U,V,C_0,C_2$ beyond the balanced profile, where (21) limits the degree argument. A1 may absorb this. [Middle-group bounds](cubic-quotients.md#bounds-that-retain-the-middle-group)
2. **B2. Cubic small lifted mass.** Use $j=C_0Ua,\ j-1=BVb,\ k=C_2Vc,\ k-1=BUd$ with $UV=Q_1$. Start with $bd=H_1/(Q_1B^2)$ bounded, which includes $B$ of order $\sqrt n$. [Row-one lift](cubic-quotients.md#lifts-on-the-row-at-n-1)
3. **B3. Cubic allocations uniformly in $m$.** Use the reciprocity test (26) to exclude a whole family of allocation products, rather than one $m$ at a time. [Reciprocity test](cubic-quotients.md#a-reciprocity-test-for-an-odd-factor-of-the-exponent-gap)
4. **B4. Index 6.** Exclude the growing simultaneous inverse configurations at $(2,1,0)$ effectively, starting from (2)–(4) of the [six-seven bridge](six-seven-bridge.md#a-bound-on-the-actual-column-at-six).
5. **B5. Index 8.** Handle the 32 open boxes at $67376\bmod88200$, and find a lower bound on $T_8$ in the hard pattern. [Octic note](octic-classes.md#a-partial-transfer-to-67376bmod88200)
6. **B6. Index 5.** Look for a cofactor equation that treats four and five together. Start after A2 reports.
7. **B7. Outside claims at index 3.** Check the October claims in the [dcanter64 repository](https://github.com/dcanter64/erdos-699) against the cubic model, in particular the band $T\le16$. Record any overlap. Most of their other index-three claims are already implied by the dyadic reduction and Lee's search. [External status](external-status.md#sweep-log)

### Parked

- **P1. Lean formalization and Left to Solve submissions.** Reactivate when the user asks, or when a result is short and stable. One candidate is the exact low-block and quotient equivalence.
- **P2. Full replay of Chhoda's middle range $10\le i\le289$.** Reactivate after V1.
- **P3. Counterexample search beyond the published ranges.** Reactivate only if a structural argument predicts specific candidate rows.

### Done

- First pass over the five frontier indices, 1 December. Outputs: the [quartic column model](quartic-columns.md), [power pairs and unit cofactors](quartic-power-pairs.md), [canonical blocks](canonical-blocks.md), [six-seven bridge](six-seven-bridge.md), [quintic columns](quintic-columns.md) and [octic classes](octic-classes.md). The [original order](queue-decision.md) is preserved.
- Cubic series, 1 December: small groups at every height, allocation products through 97, two-adic order bounds, near-threshold Thue reduction, and the monomial barrier. [Cubic note](cubic-quotients.md)

## Changing the queue

The queue should follow the evidence without churning. Any session may change it within these rules.

1. **Log every change.** Add a dated line to the change log with what changed and the evidence or reason, with a link.
2. **Changes allowed without asking the user.** Reorder items, promote a backlog item, or swap **Now** and **Next** when a trigger below applies. Add an item with the same four fields: why, first calculation, done when, stop when. Split an item, adjust a budget with a stated reason, or park an item with a reactivation condition.
3. **Triggers.** An item reaches its checkpoint, or its stop rule fires. A result changes another item's prospects, for example a lemma that transfers. The external sweep shows that the work exists elsewhere, or reports a new claim. An error appears in something an item relies on.
4. **Limits.** Keep one **Now** item and at most three **Next** items. Never delete an item: park it, or mark it done with a link. Add at most two new items in a session unless one is finished or parked in the same session. Do not reorder on preference alone.
5. **Ask the user first** before changing the goal or the five-index frontier, before dropping an index entirely, before announcing a closed index or a counterexample outside this repository, and before runs that need paid services or more than about a day of compute.
6. **Review the whole queue** every five sessions, or when **Next** is empty. Re-rank by what success would settle, the chance of reaching the checkpoint within budget, reuse across indices, and cost. Record the review in the log.
7. **Evidence for done.** A checkpoint needs a written argument in a note and a replayable check for any computation. Label each claim as an algebraic proof, reported proof, replayed certificate, bounded experiment or unresolved branch, as in the [agent instructions](../AGENTS.md).

## Change log

- **2 December 2026, full review.** The first-pass order $4\to6\to5\to8\to3$ is complete, and each index has a first deliverable. The new ranking puts A1 at index three **Now**. That is where the latest results are, a new uniform lead appeared during the review, and three is the only case without finiteness. A2 transfers the cubic machinery to four, and V1 checks the claimed closures that the frontier relies on. The four next steps in the previous handoff became A1, Q1, B1 and B2. Added the status table, the stop rules and the rules for changing the queue.

## Method reference from the first pass

These sections set out the first-pass plan of 1 December. Its deliverables are listed under [Done](#done). The methods still apply.

### Common-column model

For fixed $n,i$, factor the short numerator row $n,n-1,\ldots,n-i+1$. A prime $p\ge i$ is **active** if it divides $\binom ni$. It occurs in a unique row $n-t$. Use the full power $P=p^{v_p(n-t)}$, even when $p=i$ is prime. In that case subtract one from the exponent to decide activity, and retain $P$ to constrain the column once the prime is active.

Write $n=PN+t$ and $j=PJ+r$ with $0\le r<P$. For every active $p$, Lucas's theorem gives the exact equivalence

$$
p\nmid\binom nj
\quad\Longleftrightarrow\quad
0\le r\le t\quad\text{and}\quad
p\nmid\binom NJ.
$$

The low condition selects a residue label, and the quotient condition checks all remaining base-$p$ digits. Use CRT with the admissible column interval, maintaining the same $j$ throughout. Compare with direct gcd and an independent carry implementation on small rows. Two per-prime controls exercise different errors. At $(32,4,10)$, $p=5$ passes the low condition and fails the quotient condition. At $(26,5,6)$, the active prime $p=i=5$ passes modulo $5$ and fails modulo the full power $25$. [Phase 1 arithmetic](phase-1.md#how-the-mathematics-fits-together) · [Existing higher-digit analysis][QuinticDigits]

### The quartic low conditions

For $i=4$ define $Q_t$ to be the part of $n-t$ supported on primes at least $5$, and put $H=j(n-j)$ and $D=n-2j$. The low conditions imply

$$
Q_0^2\mid H,\qquad Q_1\mid H,\qquad Q_2\mid H(H-1),\qquad Q_3\mid H(H-2),\qquad D^2=n^2-4H.
$$

Indeed, an active prime-power component of $Q_t$ gives $H\equiv r(t-r)$ with $0\le r\le t$, and at $t=0$ both $j$ and $n-j$ are multiples of that component. Put $A=H/Q_1$.

| Row class | $Q_1$ | $Q_2$ | Necessary condition |
| --- | --- | --- | --- |
| $n\equiv48\pmod{72}$ | $n-1$ | $(n-2)/2$ | $Q_2\mid A(A-1)$ |
| $n\equiv27\pmod{72}$ | $(n-1)/2$ | $n-2$ | $Q_2\mid A(A-2)$ |

Keep the original $j$-labels available when using $H$, since it identifies $j$ and $n-j$ and can lose prime-power information at repeated roots. For example, $(n,j)=(27,6)$ gives $H\equiv1\pmod{25}$ for row $t=2$, but $j\bmod25=6$ fails the label test. The exact version is in the [quartic column note](quartic-columns.md). [Chhoda, §8][Chhoda] · [Previous fixed-slope restrictions][QuarticSlopes]

### The adjacent-row test

Within a row $n-t$, group the active prime powers sharing a label $r$. Their product $R$ divides both $j-r$ and $n-t$. Write $j=RJ+r$, $n=RN+t$ for that group. The bounds on $j,r,t$ give $0\le J/N\le 1/2$ and $|j/n-J/N|\le t/n$. For groups from two different rows $t,s$, with quotients $J/N$ and $J'/N'$, this implies

$$
|JN'-J'N|\le \frac{(t+s)NN'}{n}.
$$

If the right-hand side is below one, the integer on the left vanishes. The common slope is $(r-r')/(t-s)$, so there are only finitely many slopes in this branch. For adjacent rows an integer slope in $[0,1/2]$ must be zero, contradicting $j>i$. Many balanced groups evade the test. [Prior column constraints at six][SixCarries] · [Prior column constraints at eight][EightCarries]

### Transfer between indices

**Six from seven.** Keep the two known obstructions distinct. Chhoda's class $352\bmod1800$ has a specific product identity that cannot supply the needed size bound at its feasible exponent vector. Plasma's profile with $(r_2,r_3,r_5)=(2,1,0)$ exposes a high-residue branch and a row-only degree obstruction. An improvement needs to exclude some part of the remaining feasible region, for example through a clause tying two carries to the column. A larger catalogue of curves leaves an all-degree degree obstruction in force at the same capacities. [Chhoda, Appendix B][Chhoda] · [Six carry conditions][SixCarries] · [Six degree obstruction][SixDegree] · [Seven and nine replays][Replays]

**Five from four.** Compare the normalized equations with the published higher-digit constraints on the rational slope $j/n$. In the difficult $9\bmod72$ branch, the numerator and denominator of that slope can both grow. Apply effective $S$-unit or Runge methods once the coefficient or curve hypotheses are actually met. Logarithm estimates with constants depending on growing cofactors reproduce the known obstacle. [Quintic cofactor range][QuinticCofactors] · [Higher-digit analysis][QuinticDigits] · [Runge criterion][Runge]

**Eight from nine and from a successful eight class.** The certificate for $20826\bmod88200$ is a positive control for a search over identities. At $67376\bmod88200$, compare the inequalities that fail with the published Padé seed limitations. In the separate all-degree obstruction, test whether actual seven-adic column overlap shrinks the allowed cofactor profile. Use exact symbolic algebra and rational LP or SAT certificates, with a finite encoding justified before any all-height conclusion. [Chhoda, §8][Chhoda] · [Eight carry condition][EightCarries] · [Eight degree obstruction][EightDegree]

### The cubic case as a uniformity problem

Use the audited version of the cubic reduction $n=2^h u$ with $u$ odd. Chhoda reports $h\ge61$ for a bad pair, and a later Left to Solve note reports $n>10^{23}$. The strong structural restrictions are the two labels on the active part of $n-1$ and the three nonempty groups $C_0,C_1,C_2$ on $(n-2)/2$. The known arguments give effective finiteness in branches with a bounded $C_r$ and in specified ranges near the ends of the column interval. They leave the interior where all groups grow. Treat rational $abc$ as a guide to which size or radical relation would be enough. Use integral-point algorithms on fixed curves produced by the reduction. A sweep of a growing family of curves with no uniform bound would leave the original obstruction. [Cubic reductions][Cubic] · [Conditional finiteness][CubicABC] · [Chhoda archive][Chhoda] · [Later notes][LTS]

### Verification and search

- **Audit in dependency order.** Use the documented quick checks to understand the seven and nine certificate interfaces, followed by the full replay for the proof pieces used in the active item. Track full witness regeneration separately from endpoint checks. For Chhoda's middle range, group checks by argument and start with the narrow margins at ten and thirteen. Retire a claimed range only to the extent its proof and inputs are verified. If an issue affects an all-height closure, identify the affected branch and put it back in the queue. [Certificate guide][Replays] · [Chhoda's release][Chhoda]
- **Search where the result will teach us something.** Generate rows in surviving residue classes from prescribed prime-power valuations and sample around specific cofactor profiles. For each stage report the number of rows or columns it eliminates. Separate actual integer rows from feasible vectors in a relaxation. A reported height already covered by an existing certificate is useful for calibration, with the original certificate retained as the coverage evidence. [Lee's exact search][Lee] · [Phase 1 case table](phase-1.md#cases-from-three-through-nine)
- **Make a counterexample easy to review.** For a surviving triple, exhibit complete factorizations of the short numerator factors with primality evidence. Account for $v_p(i!)$ and give an exact Lucas digit check for every active prime, showing that every digit of $j$ is at most the corresponding digit of $n$. An independent implementation should verify the factorization, the threshold including $p=i$, and the digit certificates.
- **Close finite ranges with certificates.** For a new effective tail, compare the numerical endpoint with the existing finite coverage immediately. For any gap, estimate the number of CRT cells or intervals and validate how an interval is excluded before attempting a full run. Use integer bounds or directed intervals with a documented error bound. [Finite and infinite join examples][Completed]
- **Formalize stable interfaces first.** Useful Lean targets are the exact low-block/quotient equivalence, the prime endpoint $p=i$, the adjacent-row inequality, and the correctness of a simple witness checker. Pin Lean and Mathlib and record the precise theorem and axiom output. [Mathlib Lucas][Lucas] · [Left to Solve reduction][LTSRoot]
- **Use the #961 route when its threshold fits.** A prime above $j$ in the last $i$ numerator factors is a sufficient witness. The condition $f(j)\le i$ guarantees one and can close some growing-index regimes. It eventually fails for fixed $i$. [Bridge audit and proof](phase-1.md#what-the-sylvesterschur-bridge-gives)

[Completed]: https://erdosproblems.ai/wiki/research/erdos_699/proofs
[Replays]: https://erdosproblems.ai/wiki/research/erdos_699/computations
[Chhoda]: https://zenodo.org/records/23217290
[QuarticSlopes]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/indices_4_5_row_zero
[QuinticDigits]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_5_higher_digits
[QuinticCofactors]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_5_cofactor_range
[SixCarries]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_6_carry_constraints
[SixDegree]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_6_curve_obstruction
[EightCarries]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_8_carry_constraint
[EightDegree]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/index_8_curve_obstruction
[Runge]: https://erdosproblems.ai/wiki/research/erdos_699/methods/details/runge_curve_criterion
[Cubic]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/index_three
[CubicABC]: https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/cubic_abc
[LTS]: https://lefttosolve.com/p/Erdos699.erdos_699/agent.txt
[LTSRoot]: https://lefttosolve.com/p/Erdos699.erdos_699.R1.H2
[Lee]: https://github.com/Paulee314/erdos699/blob/b21a2954665007cd792a526bc48ff06ffe4e2ada/README.md
[Lucas]: https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Data/Nat/Choose/Lucas.lean
