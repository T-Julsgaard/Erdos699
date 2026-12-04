# Current research progress

**A3 done, 5 December 2026: tangent polynomials give three new column-order bounds at index four.** All are in the class $48\bmod72$.

- At row three, a quartic $T$ with $T(3,j)=4(j-1)^4$ proves $3^{5s}G_{r_3}^2<27n$ when the maximal three-power $3^s$ sits at an interior label.
- A quintic $U$ proves $3^{5s}uG_{r_3}^2<1130n$ at endpoint labels.
- Both need $v^5<(n-3)/C$. Otherwise $n-3<Cv^5$.
- At row zero, the sextic $R=-12H^3+6n(n-1)H^2-3n(n-1)^2(n-2)H+n(n-1)^3(n-2)^2$, the cubic companion of $Q$, proves $2^{\min(6t,a)}g_oI<n$. With Proposition 1 this gives $2^{12t}g_o^4v<4n^2/15$.

At the sample profile, no polynomial up to degree six moves the row-three windows. A3's stop rule fired there, and the barrier $\tau<3/40$ stands. A2's certificate LP double-counted the line $n=0$. It is corrected, the A2 table has an erratum, and the exact barrier is unaffected. [Tangent note](quartic-row-three.md) · [Replay](../verification/check-quartic-row-three.mjs)

**Next action:** take B1 at index three. Keep $B$ as a variable in (22) and the identity (28), and look for a relation among $U,V,C_0,C_2$ that the balanced profile violates. Q2 is done: $R$ meets the monomial barrier (21) with equality and adds nothing at index three. [Research queue](attack-plan.md#active-queue)

**V1, 4 December:** Plasma's closures at seven and nine replay in full, with no discrepancy. [Replay note](v1-plasma-replay.md)

**A2, 4 December:** in the class $48\bmod72$, $2^{6t}g_o^3E<4n/15$, with a barrier at the sample profile. [Two-adic note](quartic-two-adic.md)

**Latest research checkpoint (1 December): at index three, the near-threshold column orders reduce to fixed binary cubics.** For any fixed upper bound on $h-6t$, (24) effectively bounds the bad pairs, including varying $u$. Equation (25) gives the analogous reduction for $h-3s$ with bounded $u$. On dyadic rows, the replay gives $h-6t\ge7$ when $\lambda=1$, $h-6t\ge4$ when $\lambda=3$, and $h-3s\ge6$ when $\lambda=1$. The open regime allows growing gaps and growing allocations. [Boundary reductions and checks](cubic-quotients.md#effective-finiteness-near-the-two-adic-thresholds)

## Start here

0. Run the external sweep in [external status](external-status.md) and log what changed. Last sweep: 4 December 2026. The strict variant's large-$i$ hypothesis is now proved on Left to Solve, but ineffectively. No outside source has closed a frontier index or duplicated the December cubic and quartic results.
1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Work on the **Now** item in the [research queue](attack-plan.md#active-queue). Its entry gives the reason, first calculation, checkpoint and stop rule. Quick task Q1 can run alongside it. The [status table](attack-plan.md#status-by-index) summarizes every index.
3. Before finishing, update the queue under its [rules](attack-plan.md#changing-the-queue), add a line to its change log, and replace the first paragraph of this page with the new checkpoint.

The [quartic model](quartic-columns.md) and [conic follow-up](quartic-power-pairs.md) exclude the two classes through $10^{1000}$ in an independent replay and exclude unit rough cofactors at all heights. Chhoda's archive already gives stronger bare cofactor constants and also enumerates inverse rows. The [invariant comparison](canonical-blocks.md) identifies precisely what the common-column grouping and higher digits add. The intermediate growing-cofactor branch remains open.

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)
- The [quartic exponent checker](../verification/check-quartic-power-pairs.mjs) with argument $1000$ checks 6,947,892 exponent pairs per class through $10^{1000}$. Its four surviving rows all have $Q_0=1$, and the unit-cofactor proof reduces them to the shorter column replay. [Exponent enumeration](quartic-power-pairs.md#enumeration-in-the-exponent-plane)
- The [six-to-seven checker](../verification/check-six-seven-bridge.mjs) checks the explicit degree-20 product, strict six point profile, 9,378 conic tuples, one rational seven leaf and 192 source margins. The [six power-pair checker](../verification/check-six-power-pairs.mjs) enumerates 4,742,851 pairs through $h=10^{1000}$, retaining zero rows in the hard box. [Replay instructions](six-seven-bridge.md#replay-and-exact-row-enumeration)
- The [canonical-block checker](../verification/check-canonical-blocks.mjs) checks 694,675 prime valuations including active and inactive $p=i$ cases, 13,456 quartic invariants, and two full-Lucas controls with additional divisibility. [Formulas and controls](canonical-blocks.md)
- The [quintic column checker](../verification/check-quintic-columns.mjs) verifies ten explicit products, the integer bounds and 61,582 low-label comparisons. The [quintic power-pair checker](../verification/check-quintic-power-pairs.mjs) tests 6,949,986 exponent pairs per class through $10^{1000}$ and retains no rows in the complete target boxes. [Proof and domains](quintic-columns.md)
- The [octic frontier replay](../verification/check-eight-frontier.py) checks 948 archived scalar witnesses, the $7/6$ endpoint, and the rank of the selected-overlap jet matrix. The [octic column checker](../verification/check-octic-columns.mjs) checks the explicit carry bounds and 4,739,532 exponent pairs through $h=10^{1000}$. No candidate satisfies the four-cofactor box there. [Replay instructions](octic-classes.md#reproduction-and-bounded-exact-rows)
- The [cubic checker](../verification/check-cubic-quotients.mjs) also proves the threshold identities (27) and (28) by grid evaluation.
- The [two-adic quartic checker](../verification/check-quartic-two-adic.mjs) checks the identities for $Q$, the divisibility $2^{6t+2}g_o^3Q_1^3Q_2^2E\mid HQ$ on 2,000 constructed class-48 columns, and the barrier certificate in exact arithmetic. [Proposition and barrier](quartic-two-adic.md) [Identities](cubic-quotients.md#the-first-order-expansion-of-24-repeats-the-product-of-1)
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
