# Research queue for Erdős Problem 699

This file decides what the next session works on. Check the status table, take the item marked **Now**, and start with its first calculation. Agents may change the queue within the [rules below](#changing-the-queue), and every change gets a dated line in the [change log](#change-log). Last full review: 5 December 2026, after B9.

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
| $i=7,9$ | Plasma's all-height claims of 19 October, pending review. | V1, 4 December: every retained certificate at both indices regenerates exactly at the pin, including all joint witness sequences. [Replay note](v1-plasma-replay.md) | Review of the deductions (P5). |
| $i=8$ | 127 classes modulo 88200. A bad row needs $n>2^{1698583}$. Ineffective finiteness. | Certificate for $20826$ replayed. Class $67376$ closed at all heights, conditional on four reported inputs: the record frontier, the content premises of 933 Padé edges, 20 pencils and three borrowed pair alternatives. The frontier derivation and the endpoints of all 1,363 edges replay (B5, B8, B9). Overlap bound in the pattern $(1,3,0,2)$. [Octic note](octic-classes.md#how-the-67376-frontier-was-derived) | Of the 127 open classes, 119 put $2,3,5,7$ on four different rows and have no square-centre identity. The other centred class is $72226$ (B11). Also open: the content premises (B12), the hard pattern, and any effective bound. |
| $i=6$ | 23 classes modulo 1800. A bad row needs $n\ge2^{23881424}$. Ineffective finiteness. | Seventh-row column bound at $(2,1,0)$. Lines and conics cannot improve it. [Six-seven bridge](six-seven-bridge.md) | Effective exclusion of the growing inverse configurations, which are the $S$-unit pair (5) with cofactors near $h^{.31}$ (P7). |
| $i=5$ | Classes $9,64\bmod72$. A bad row needs $n>2^{1010000}$. Ineffective finiteness. | Exact symmetric low-label system. A quotient-digit family is excluded at large heights. All-degree obstruction at class nine. Column orders $6\tau,5\sigma<3-6\mu-5\nu$, with a contact barrier below. [Quintic note](quintic-columns.md) | Growing cofactors, where linear forms in logarithms are too weak. |
| $i=4$ | Classes $27,48\bmod72$. A bad row needs $n>2^{1010000}$. Ineffective finiteness. | Exact column model. Classes with $u=1$ or $v=1$ excluded at every height. Class 48: $2^{6t}g_o^3E<4n/15$ and $2^{\min(6t,a)}g_oI<n$ at row zero. At row three, $3^{5s}G^2<27n$ (interior) and $3^{5s}uG^2<1130n$ (endpoint), when $v\ll n^{1/5}$. Barriers at the sample profile up to degree six. [Quartic columns](quartic-columns.md) · [Power pairs](quartic-power-pairs.md) · [Invariants](canonical-blocks.md) · [Two-adic order](quartic-two-adic.md) · [Tangent polynomials](quartic-row-three.md) | The intermediate regime, for example $u\sim n^{1/10},\ v\sim n^{3/10}$, including all odd columns. Two-adic windows at $u$ bounded. |
| $i=3$ | $n=2^hu$ with $h\ge61$ (Chhoda) and $3u^3<2^h$. A reported search gives $n>10^{23}$, not replayed. Finiteness only under $abc$. | $C_0,C_2\ge11$ and $C_1\ge23$ at every height. Outer allocation product $m\ge\max(101,2\sqrt u+1)$ on twice-square rows; the square tests always retain three algebraic families, so the Jacobi step needs $m$ fixed (Proposition 7). Two-adic order bounds (19), (20). Bounded gaps reduce to Thue equations. Monomial barrier (21). The first-order threshold bound reduces to (1), by (27). Rows one and two admit $B\sim n^{1/3}$ on the rational cubic (29), which row zero excludes. The remainder $R=n\bmod j$ satisfies $R\ge13$ and $n-1\le3(R-1)(Q+R-1)$ (Proposition 8). Each fixed pair $(bd,H/(Q_1A))$ leaves effectively finitely many columns (Proposition 6). [Cubic note](cubic-quotients.md) | Unconditional finiteness. The regime with growing gaps $h-6t,\ h-3s$ and growing allocations. Any exclusion of the middle sector must use row zero. Bounded $bd$ with an intermediate divisor, (31). |

At $4,5,6,8$ finiteness is known but not effective. The bounded exclusions there are astronomically high, so any effective bound below them closes an index once the bounded computation is verified. At $3$, finiteness itself is open.

## Active queue

Each item gives the reason for its rank, the first calculation, a checkpoint that counts as done, and a stop rule. Work on **Now** unless it is blocked. If it is blocked, record why and take the first **Next** item.

### Now

**Q4. Unequal quadratic coefficients in the balanced sextic.** Split from Q3 on 5 December 2026 after its subgroup exclusions. Budget: one session.

- **Why.** Q3 excludes centred reflection and constant or linear difference. The remaining unequal-coefficient branch could still realize the fully balanced profile using rows one and two. [Cubic note](cubic-quotients.md#when-the-row-one-cubics-have-the-same-quadratic-coefficient)
- **First calculation.** Normalize to $U=x^3+px+q$, $V=x^3+x^2+rx+s$. Compute the seven remainder and trace equations in $p,q,r,s,T$ with the denominators localized at $T\operatorname{Res}(U,V)$. Start elimination with the trace square condition and the leading remainder coefficients. [Reduced system](cubic-quotients.md#reduction-to-the-two-row-one-cubics)
- **Done when.** An exact rational family passes the low-label checks, or an exact elimination settles the system.
- **Stop when.** One session leaves a system with an unresolved rationality condition. Record the reduced variables and equations.

### Next

**B12. Content premises of the 67376 edges.** Added on 5 December 2026, after B9. Budget: one session of computation.

- **Why.** After B9 the closure of $67376$ depends on four reported inputs. The content premises of the 933 active edges are the only one that is a finite computation of a known form, done at $20826$ for a single shape.
- **First calculation.** For each active shape compute $\log D_m/m$ exactly for $M_0\le m\le10^6$ with a prime sieve, as `i8_content_8859.py` does. Give an analytic tail from explicit bounds for $\theta(x)$, as in `general_pade.analytic`. Check that $\log D_m\ge Gm$ throughout.
- **Done when.** Every active edge has a replayed content certificate, or the failing edges are dropped and the frontier is re-derived without them.
- **Stop when.** The computation needs more than about a day. Ask the user first.

**B16. Sharpened Padé thresholds at index eight.** Added on 5 December 2026, after B13. Claimed by Claude (`coordination/claude.md`). Budget: two sessions.

- **Why.** B13 found that the failing record corners of the distinct-row class $14752$ need alternatives about $.02$–$.07$ stronger. The $72226$ corners need a similar amount (B11, B14, Claude's handoff). At seven and nine, Plasma closed every class by sharpening the same Lemma alt: block adjustment of the Padé index, and sharper Chebyshev estimates for the coefficient content. A gain of a few hundredths at index eight would let the existing LP close classes of both kinds. This is the one lever that bears on all 127 open classes.
- **First calculation.** Read Plasma's `pade_block_adjustment`, `prime_power_gcd` and `joint_numerical_thresholds` pages. Implement the sharpened endpoint for one seed and shape used at $14752$, and compare its thresholds with Lemma alt's. Then re-run the B13 screen with the sharpened alternatives.
- **Done when.** The threshold gain is measured for the main index-eight seeds and the B13 screen is re-run with it, or the sharpening is shown not to apply at eight.
- **Stop when.** Two sessions pass without either.

### Backlog

These items are ready to start, in rank order. Promote one when an item above finishes or stops.


### Parked

- **B15. An all-degree obstruction at the hard 72226 corner.** The first line-and-conic test gives weighted degree $1.08049$ with every tested curve inequality and $.93652$ without those inequalities. Parked on 5 December. Reactivate with a way to enforce only the actual support inequalities, or with a higher-degree curve that changes the auxiliary cover. [Octic scout](octic-classes.md#line-and-conic-obstruction-test-at-the-hard-corner)
- **P1. Lean formalization and Left to Solve submissions.** Reactivate when the user asks, or when a result is short and stable. One candidate is the exact low-block and quotient equivalence.
- **P2. Full replay of Chhoda's middle range $10\le i\le289$.** Reactivate after V1. V1 is done (4 December), so P2 can be promoted at the next queue review.
- **P3. Counterexample search beyond the published ranges.** Reactivate only if a structural argument predicts specific candidate rows.
- **P4. A1, uniform control of the two-adic threshold families at index 3.** Parked on 2 December 2026 under its stop rule. The lead is the identity (27), which is a weakening of (9). The obstruction is in the [cubic note](cubic-quotients.md#the-first-order-expansion-of-24-repeats-the-product-of-1). Reactivate if a divisibility for $w$ or $r_0$ beyond (1) appears, or a root-approximation bound that is uniform in $a$ for $aY^3-Y^2+Y-1$.
- **P7. B4, effective exclusion at index six.** Parked on 5 December 2026 under its stop rule, after two sessions. The rows are the $S$-unit pair (5) of the [six-seven bridge](six-seven-bridge.md#the-inverse-configurations-as-s-unit-equations). Bounded cofactors are effectively finite, but at the hard box Matveev's bound fails by a factor of about $.31K\log\log h$. The column identities (6) have no bounded parameter there. Reactivate if a column condition gives an equation in the exponents $(a,c)$ rather than an inequality, or if a bound for linear forms becomes available whose dependence on the height of the third logarithm is below linear.
- **P6. B2, the cubic sector of bounded $bd$.** Parked on 5 December 2026 under its stop rule, after two sessions. Proposition 6 closes each fixed pair $(e,r)$, and (31) shows that bounded $r$ is bounded $\alpha$. The obstruction is the intermediate-divisor surface $B(eB+\alpha)^2+\lambda(eB+2\alpha)=\lambda\alpha2^hu$, on which rows one and two force no curve. Reactivate if a divisibility from row zero bounds $\alpha$ or ties it to $B$, or if a quartic integral-point routine (Magma) becomes available to compute the points of Proposition 6. [Cubic note](cubic-quotients.md#bounded-bd-and-bounded-hq_1a)
- **P5. Review of Plasma's deductions at seven and nine.** Parked on 4 December 2026 after V1. V1 replayed the certificates but not the analytic steps that turn them into a proof: the source clauses, the numerical source bounds, the interpolation framework and the reused interpolation ranks. Reactivate if the claim page's review stalls or reports a gap, or if the frontier argument comes to depend on a specific step.

### Done

- First pass over the five frontier indices, 1 December. Outputs: the [quartic column model](quartic-columns.md), [power pairs and unit cofactors](quartic-power-pairs.md), [canonical blocks](canonical-blocks.md), [six-seven bridge](six-seven-bridge.md), [quintic columns](quintic-columns.md) and [octic classes](octic-classes.md). The [original order](queue-decision.md) is preserved.
- Cubic series, 1 December: small groups at every height, allocation products through 97, two-adic order bounds, near-threshold Thue reduction, and the monomial barrier. [Cubic note](cubic-quotients.md)
- **A2**, 4 December, in one session. Both checkpoints were reached. Proposition 1, $2^{6t}g_o^3E<4n/15$ in the class $48\bmod72$, comes from $HQ$ and is new when $6\mu+3\nu+\varepsilon<1$. At the sample profile $u\sim n^{1/10},\ v\sim n^{3/10}$, an exact Bézout certificate shows that no polynomial improves the earlier $\tau<3/40$. [Two-adic note](quartic-two-adic.md) · [Replay](../verification/check-quartic-two-adic.mjs)
- **V1**, 4 December, in one session. Every retained certificate of Plasma's closures at seven and nine regenerates exactly at the pinned revision on an independent machine, including 9,811,438 and 11,599,987 joint witnesses with matching SHA-256 sequence digests. No discrepancy. [Replay note](v1-plasma-replay.md)
- **A3**, 4–5 December, in one session. Propositions 2 and 3 bound the three-adic order at row three: $3^{5s}G_{r_3}^2<27n$ at interior labels and $3^{5s}uG_{r_3}^2<1130n$ at endpoint labels, when $v\ll n^{1/5}$. Proposition 4 gives $2^{\min(6t,a)}g_oI<n$ from the sextic $R$. At the sample profile no polynomial up to degree six moves the row-three windows, so the stop rule fired there. A double-counting error in A2's certificate LP was corrected. [Tangent note](quartic-row-three.md) · [Replay](../verification/check-quartic-row-three.mjs)
- **B1**, 5 December, in one session, through its second checkpoint. The rational cubic (29) passes every low label on rows one and two, with $B=y\sim n^{1/3}$ and row two exactly balanced. So the four bounds (22) admit a realizable relaxed profile. A Bézout identity gives $\gcd(n,j)\mid16$ on the curve, so row zero excludes it. Through $h\le4000$ it meets no dyadic row. Any exclusion of the middle sector must use row zero. [Cubic note](cubic-quotients.md#a-rational-family-of-relaxed-columns-with-middle-group-n13) · [Replay](../verification/check-cubic-middle-family.mjs)
- **B13**, 5 December, in part of a session (checkpoint reached as a measurement). At $14752$, rows $(0,1,2,3)$, 294 of the 466 record corners fail the row-only LP with the generic 90,933-column pool. The uniform raise that certifies them has median $.021$, 90th percentile $.049$ and maximum $.066$. [Note](octic-distinct-rows.md)
- **B9**, 5 December, in part of a session. The 948 record corners for rows $(0,2,1,1)$, branched on the 1,363 edges of `i8_edges_67376_all98.json`, give exactly the 19,335 stored corners; 933 edges are active. All 1,363 edges pass the 384-bit endpoint inequalities of the $20826$ Padé check. Only their content premises ($G$ at $49/50$ of the asymptotic rate) remain reported. python-flint 0.9.0 was installed, and the $20826$ `--pade --rank` checks pass. [Octic note](octic-classes.md#how-the-67376-frontier-was-derived) · [Checker](../verification/check-octic-67376-edges.py)
- **Q1**, 5 December, in part of a session. The allocation replay now covers $7\le m\le99$: the family II branch at $m=99$ is closed by a separate orbit checker over 19,032,486 states, and the other 11,479 branches by the existing tests. So $m\ge\max(101,2\sqrt u+1)$ on twice-square rows. [Cubic note](cubic-quotients.md#replay-for-larger-fixed-allocation-products) · [Orbit check](../verification/check-cubic-m99-jacobi.mjs)
- **B10**, 5 December, in part of a session, through its second checkpoint. The divisibilities (32) and Proposition 8 follow from the labels on rows one and two, so the relaxed family (29) satisfies them (5,555 members checked). No range of columns is excluded without new row-zero input. [Cubic note](cubic-quotients.md#quotient-and-remainder-of-the-column)
- **B7**, 5 December, in one session. The dcanter64 band $T\le16$ at three is implied by Proposition 8: the remainder $R=n\bmod j$ satisfies $R\ge13$ and $n-1\le3(R-1)(Q+R-1)$, so the band has $n\le586$. Their other claims at three were already implied. The repository is unchanged since 31 October. [Cubic note](cubic-quotients.md#quotient-and-remainder-of-the-column)
- **B8**, 5 December, in one session. All 19,277 stored primal solutions at $67376$ replay exactly with positive gaps, the least being $3.59\cdot10^{-5}$. With constants computed as for $20826$, every corner certificate applies above 135,112 bits, and the pencil nonvanishing cutoffs are at most $2^{297923}$, below Chhoda's $2^{1698583}$. The frontier's derivation is not reproduced (B9). [Octic note](octic-classes.md#every-corner-of-the-67376-frontier-has-an-exact-certificate) · [Replay](../verification/check-octic-67376.py)
- **B5**, 5 December, in one session. All 232 branch corners of the 58 open corners at $67376\bmod88200$ get exact positive gaps from the screen's column pool: six explicit quartics and three of Chhoda's interpolation pencils. The least gap is $.00213$ and the thresholds lie below $2^{58594}$. The class still needs the exploratory frontier certified (B8). [Octic note](octic-classes.md#all-58-corners-close-with-the-screens-own-columns) · [Replay](../verification/check-octic-67376.py)
- **B3**, 5 December, in one session, through its second checkpoint. Proposition 7: every odd allocation product $m$ carries two exact solutions of (16) at $d_0=v_2(m-1)$, and a third when $m+1$ is a power of two. They pass every congruence and square test, so the exclusion of $d\ne d_0$ needs a Jacobi step whose constant is the value of a fixed cubic or quartic at $m-1$. That step depends on the doubling orbit modulo the constant, so the test needs $m$ fixed. For $7\le m\le97$ the 96 branches that reach that step are exactly these families. [Cubic note](cubic-quotients.md#algebraic-families-that-every-square-test-retains) · [Replay](../verification/check-cubic-outer-allocations.mjs)
- **B6**, 5 December, in one session, through its first checkpoint. Proposition 5: $H^3H_1^2H_2$ with its smooth power gives $6\tau<3-6\mu-5\nu$ at the origin and $5\sigma<3-6\mu-5\nu$ at row one, in both classes. Lines, conics and cubics give nothing more. Exact Bézout certificates show that no polynomial excludes column orders up to $1/20$, $3/50$, $1/40$ and $7/200$ at the sample profiles. Between these and Proposition 5 the branch is open. [Quintic note](quintic-columns.md#column-orders-and-contact-along-the-smooth-rows) · [Replay](../verification/check-quintic-contact.py)
- **Q2**, 5 December. $R$ gives nothing new at index three. It is another equality case of the monomial barrier (21), and its bound is weaker than (19). [Cubic note](cubic-quotients.md#the-unshifted-monomial-threshold-at-every-degree)

- **B11**, 5 December. Continued the $67376$ pipeline on $72226$. The exact Pell enumeration confirms eight seeds. Directed endpoint checks give 2,257 alternatives conditional on content. Their 212 maximal vectors refine 348 open corners to 4,728; 3,552 have exact rational positive gaps, leaving 1,176, including 137 unchanged original corners. The largest direct target deficit among unchanged original corners is $.0034$. [Result and replay](octic-classes.md#conditional-refinement-at-72226)

- **B14**, 5 December. Exact one-coordinate thresholds $(.4853,.4382,.6612,.0490)$ for the hard $72226$ corner, from duals verified for all 90,933 archived columns. All 32 matching archival coefficient edges and the bounded 859-seed scout miss these one-edge targets. [Thresholds and replay](octic-classes.md#exact-one-coordinate-targets-at-72226)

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

- **5 December 2026, Q3 split after two subgroup exclusions.** The centred symmetric sextic and both equal-coefficient cases are ruled out. Q4 is **Now** for the normalized unequal-coefficient system. The unrestricted balanced sextic and the five-index frontier remain open. [Proof](cubic-quotients.md#when-the-row-one-cubics-have-the-same-quadratic-coefficient)
- **5 December 2026, B13 done; B16 added (Claude).** The distinct-row class $14752$ and the square-centre class $72226$ are both short by a few hundredths in exponent at their failing corners. More shapes from the same seeds and more row-only columns do not visibly close that. B16 measures whether Plasma's sharpened Padé thresholds from seven and nine supply it, which would bear on every open class at eight. B12 stays **Next**, owned by Claude. [Note](octic-distinct-rows.md)
- **5 December 2026, Q3 first calculation.** Row-one interpolation and the first row-two trace reduce the balanced system to the two monic cubics and one scalar. The reduced cubic remainder and second trace exactly enforce the row-two multiplicities. Start the elimination in the centred symmetric branch. [Reduction](cubic-quotients.md#reduction-to-the-two-row-one-cubics)
- **5 December 2026, B15 parked.** The first line-and-conic test leaves the profile open, triggering its stop rule. Q3 moves to **Now** for the balanced cubic sector while Claude owns B12 and B13. [Octic scout](octic-classes.md#line-and-conic-obstruction-test-at-the-hard-corner)
- **5 December 2026, B14 done.** Exact duals over the full archived column pool give the four one-coordinate targets at the selected $72226$ corner. The archived and bounded coefficient screens miss them. B15 is **Now** to test a polynomial barrier at that corner, while Claude owns B12 and B13. [Thresholds](octic-classes.md#exact-one-coordinate-targets-at-72226)
- **5 December 2026, B11 done.** The residual frontier identifies the missing targets at $72226$. B14 is **Now** to resolve one worst original corner and test coefficient seeds there. Claude owns B12 and B13. [Result](octic-classes.md#conditional-refinement-at-72226) · [Coordination](coordination/README.md)
- **2 December 2026, full review.** The first-pass order $4\to6\to5\to8\to3$ is complete, and each index has a first deliverable. The new ranking puts A1 at index three **Now**. That is where the latest results are, a new uniform lead appeared during the review, and three is the only case without finiteness. A2 transfers the cubic machinery to four, and V1 checks the claimed closures that the frontier relies on. The four next steps in the previous handoff became A1, Q1, B1 and B2. Added the status table, the stop rules and the rules for changing the queue.
- **2 December 2026, A1 stopped.** The lead for (24) satisfies $N=2H^2H_1/(G^2Q_1^3M^2)$ exactly, so it is the product of (1) and weaker than (9). The stop rule fired in the first session. A1 parked as P4, A2 promoted to **Now**, and B1 promoted to **Next** as the remaining cubic route. The identity $Tw_1=\lambda B+Gr_0$ also shows that the two threshold families split by the parity of $j$. [Cubic note](cubic-quotients.md#the-first-order-expansion-of-24-repeats-the-product-of-1)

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
- **4 December 2026, A2 done.** Proposition 1 and the barrier certificate meet both checkpoints. The polynomial route is exhausted at the sample profile, but tangent polynomials remain open where $u,v$ are small and at row three. V1 is promoted to **Now** as the first **Next** item. A3 is added to **Next** for the undecided windows. B6's start condition is met. [Two-adic note](quartic-two-adic.md)
- **4 December 2026, V1 done.** Both indices replay in full with no discrepancy. A3 is promoted to **Now**. The deduction review is parked as P5, since it is a referee task rather than a computation. P2's trigger has fired, and it is left for the next queue review. [Replay note](v1-plasma-replay.md)
- **5 December 2026, A3 done.** Its checkpoint and its stop rule were both reached. Propositions 2–4 exclude parts of the small-cofactor windows. Degree six leaves the sample-profile row-three windows open. B1 moves to **Now**. B6 is promoted to **Next**, with a sharper first calculation, because the tangent search was the productive tool at index four. Q2 is added, since $R$ also makes sense at index three. Correction: A2's certified LP values double-counted the line $n=0$. The fix is recorded in both notes, and the exact barrier stands. [Tangent note](quartic-row-three.md)
- **5 December 2026, B9 done; full queue review (Next was empty).** B9 reached its checkpoint in part of a session, once the archive's own producer showed the source: the record frontier and the `all98` edges, not the screen's 120 corners and the `wide98` edges. Review: index eight has 127 open classes. Of these, 119 put the four primes on four different rows, 8 share a row, and only $67376$ and $72226$ have the centred pattern. So the 67376 pipeline can close at most one more class. B11 ($72226$) is **Now**, because it reuses every tool from B5, B8 and B9 and has a cheap first test. B12 (content premises) and B13 (what the 119 distinct-row classes need) are **Next**. B13 is the item that bears on closing index eight. Index three keeps no active item: P4 and P6 wait for a row-zero input, and Proposition 7 rules out extending $m$ step by step. The external sweep (Plasma's guide, last updated 16 October) shows nothing new at $3,4,5,6,8$. [Octic note](octic-classes.md#how-the-67376-frontier-was-derived)
- **5 December 2026, Q1 done.** The bound on the outer allocation product rises from 99 to 101. No queue change follows from it: Proposition 7 shows that each further product needs its own Jacobi replay, so extending $m$ one step at a time is not a route to the open regime. The user has since approved installing python-flint, so B9 is unblocked and is the working item. [Cubic note](cubic-quotients.md#replay-for-larger-fixed-allocation-products)
- **5 December 2026, B10 done.** Proposition 8 is a consequence of the row-one and row-two labels, and family (29) satisfies it. **Next** is empty. Queue review: B9 stays **Now**, blocked on python-flint. No backlog or parked item is promoted, because the remaining ones either need the user (P1, P2's compute) or lack a new input (P4, P6, P7). Q1 is the working task, since Proposition 7 identified its hard progression. [Cubic note](cubic-quotients.md#quotient-and-remainder-of-the-column)
- **5 December 2026, B7 done.** Their elimination step gives Proposition 8 here, which implies the band. B9 moves to **Now**, blocked on the user's approval of python-flint. B10 is added as **Next**, to combine Proposition 8 with the two-adic bounds, and it is the working item while B9 waits. [Cubic note](cubic-quotients.md#quotient-and-remainder-of-the-column)
- **5 December 2026, B8 done.** Every corner of the stored $67376$ frontier has an exact certificate below Chhoda's height bound. Refining the base frontier by the archive's 473 edges does not reproduce the stored corners, so the coverage is still a reported exploratory claim. B9 is added as **Next** to reconstruct it, and it needs python-flint, which requires the user's approval to install. B7 moves to **Now** because it has no such blocker. [Octic note](octic-classes.md#every-corner-of-the-67376-frontier-has-an-exact-certificate)
- **5 December 2026, B5 done.** The screen's full column pool closes all four branches at each of the 58 corners. The decisive columns are three virtual pencils, which the product $F$ could not replace. B8 is added as **Now**, since certifying the rest of the frontier could close the class. B7 stays **Next**. [Octic note](octic-classes.md#all-58-corners-close-with-the-screens-own-columns)
- **5 December 2026, B4 stopped.** Session two wrote the cubic column identities (6) at index six. In the hard box the size product gives $H\ge c\,h^{1.886}$, so $r\ge c\,h^{.596}$ and $e\ge c\,h^{.906}$: no parameter is bounded. Both routes failed within budget, so B4 is parked as P7. B5 moves to **Now**. B7 is promoted to **Next**, because it is a one-session review that may supply a missing input at three. [Six-seven bridge](six-seven-bridge.md#the-inverse-configurations-as-s-unit-equations)
- **5 December 2026, B4 session one.** The row conditions are the $S$-unit pair (5). Cofactors of size $h^{.31}$ give a third logarithm of height proportional to $\log h$, so Baker's method fails as at index five. The column bounds (2)–(4) are inequalities and force no curve. Session two tries the cubic column identities. [S-unit form](six-seven-bridge.md#the-inverse-configurations-as-s-unit-equations)
- **5 December 2026, B3 done.** The second checkpoint is met: Proposition 7 shows that the square tests always keep three explicit algebraic families, and the Jacobi step for them depends on $m$. B4 moves to **Now**. B5 is promoted to **Next**, because its first calculation reuses A3 and its budget is one session. B7 stays in the backlog. Q1 is now known to concern family II at $m=99$. [Cubic note](cubic-quotients.md#algebraic-families-that-every-square-test-retains)
- **5 December 2026, B2 stopped.** Session two wrote the columns as $\alpha\delta=e(eB^2+\lambda)$ with $r\asymp\alpha$, identity (31). Bounded $r$ is Proposition 6, and the rest is an intermediate-divisor surface with one exponential equation, which is neither a curve nor a Thue–Mahler equation. A dyadic search over 7,031 rows with $h\le52$ and $e\le10^5$ found no candidate. Neither checkpoint was reached in two sessions, so B2 is parked as P6. B3 moves to **Now**. That left **Next** empty, so the queue was reviewed. B4 is promoted to **Next**: an effective bound at six would close an index once the bounded computation is verified, and its first calculation is cheap. B5 and B7 stay in the backlog. P2 stays parked, since a full replay of the middle range costs more than a session. [Cubic note](cubic-quotients.md#bounded-bd-and-bounded-hq_1a)
- **5 December 2026, B2 session one.** Identity (30) puts every column with fixed $(e,r)$ on a genus-one quartic, so each fixed pair is effectively finite (Proposition 6). Bounded $e$ alone is not enough: a Pell sequence with $B$ even satisfies (30) for $e=1$. The second session starts from the conic $Z^2=e^2B^2+\lambda^2Y^2+\lambda e$ with $n=2^hu$. The B6 search at $\tau=.07$ finished with no violator through degree five. [Cubic note](cubic-quotients.md#bounded-bd-and-bounded-hq_1a)
- **5 December 2026, B6 done.** Proposition 5 meets the first checkpoint, and the certificates show that contact adds no index-four-style tangent polynomial in degree at most three. B2 moves to **Now** and B3 to **Next**. B3 is promoted because B1 identified the dyadic shape of row zero as the necessary input, and (26) uses it. [Quintic note](quintic-columns.md#column-orders-and-contact-along-the-smooth-rows)
- **5 December 2026, B1 done.** The relaxed search through $n\le10^8$ led to the rational cubic (29), a barrier for relations built from rows one and two. B6 moves to **Now** and B2 to **Next**. B2's bounded-$bd$ sector is not reached by the family. Q3 is added for the balanced sextic. [Cubic note](cubic-quotients.md#a-rational-family-of-relaxed-columns-with-middle-group-n13)
- **5 December 2026, Q2 done.** The sextic $R$ meets (21) with equality and gives no improvement at index three. [Cubic note](cubic-quotients.md#the-unshifted-monomial-threshold-at-every-degree)
