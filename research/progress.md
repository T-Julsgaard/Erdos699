# Current research progress

**At index three, small groups are now restricted by an exact periodic sieve.** It gives $C_0\ge11$, and reduces $C_2<11$ or $C_1<23$ to three explicit Pell-type branches on power-of-two rows. Quotient-digit lifts also exclude the branch with $\gcd(n,j)\ge n^{1/5}$ and lifted middle mass at least $C_1/3$. The large-group cubic problem and the three small Pell branches are open. [Cubic proof and replay](cubic-quotients.md)

## Start here

1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Resolve a specific small-group branch, starting with $C_2=7$. The remaining row is $n=2^h$, $h\equiv4\bmod21$, and $X^2-7Y^2=-6$ with $X=2n-3$, $Y=2j-1>0$, and $Y\equiv3\bmod7$. Retain the sign, the admissible column interval, and the other labels in any integral-point or modular calculation. [Small-group equations](cubic-quotients.md#small-groups-by-exact-periodic-tests)
3. If the Pell branch provides no uniform input for the large groups, test whether actual quotient digits give a lower bound on $W_1$ in the middle group. The necessary bound $g^4W_0^2W_1<\lambda^3 n/8$ already supplies a discriminating threshold. [Lifted divisibilities](cubic-quotients.md#what-the-actual-quotient-digits-give)

The [quartic model](quartic-columns.md) and [conic follow-up](quartic-power-pairs.md) exclude the two classes through $10^{1000}$ in an independent replay and exclude unit rough cofactors at all heights. Chhoda's archive already gives stronger bare cofactor constants and also enumerates inverse rows. The [invariant comparison](canonical-blocks.md) identifies precisely what the common-column grouping and higher digits add. The intermediate growing-cofactor branch remains open.

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#1-start-with-one-common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)
- The [quartic exponent checker](../verification/check-quartic-power-pairs.mjs) with argument $1000$ checks 6,947,892 exponent pairs per class through $10^{1000}$. Its four surviving rows all have $Q_0=1$, and the unit-cofactor proof reduces them to the shorter column replay. [Exponent enumeration](quartic-power-pairs.md#enumeration-in-the-exponent-plane)
- The [six-to-seven checker](../verification/check-six-seven-bridge.mjs) checks the explicit degree-20 product, strict six point profile, 9,378 conic tuples, one rational seven leaf and 192 source margins. The [six power-pair checker](../verification/check-six-power-pairs.mjs) enumerates 4,742,851 pairs through $h=10^{1000}$, retaining zero rows in the hard box. [Replay instructions](six-seven-bridge.md#replay-and-exact-row-enumeration)
- The [canonical-block checker](../verification/check-canonical-blocks.mjs) checks 694,675 prime valuations including active and inactive $p=i$ cases, 13,456 quartic invariants, and two full-Lucas controls with additional divisibility. [Formulas and controls](canonical-blocks.md)
- The [quintic column checker](../verification/check-quintic-columns.mjs) verifies ten explicit products, the integer bounds and 61,582 low-label comparisons. The [quintic power-pair checker](../verification/check-quintic-power-pairs.mjs) tests 6,949,986 exponent pairs per class through $10^{1000}$ and retains no rows in the complete target boxes. [Proof and domains](quintic-columns.md)
- The [octic frontier replay](../verification/check-eight-frontier.py) checks 948 archived scalar witnesses, the $7/6$ endpoint, and the rank of the selected-overlap jet matrix. The [octic column checker](../verification/check-octic-columns.mjs) checks the explicit carry bounds and 4,739,532 exponent pairs through $h=10^{1000}$. No candidate satisfies the four-cofactor box there. [Replay instructions](octic-classes.md#reproduction-and-bounded-exact-rows)
- The [cubic checker](../verification/check-cubic-quotients.mjs) validates the periodic tests and the bounded exclusion through $30{,}000{,}000$ under the known dyadic reduction. [Cubic replay](cubic-quotients.md#bounded-replay)

## Working frontier

The default queue is $4\to6\to5\to8\to3$. The five-index frontier uses the published computer-assisted closures at seven and nine, whose full independent replays remain outstanding. Use the Phase 1 record for which claims rely on which inputs. [Ordered queue](attack-plan.md#ordered-queue) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
