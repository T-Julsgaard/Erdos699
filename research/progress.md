# Current research progress

**At index six, the seven comparison is complete for the hard profile.** Removing the seventh numerator row changes the selected rational witness's limiting margin from $41.12$ to a deficit of $67.88$. All 192 applicable relaxed source clauses are satisfied at the profile. A degree-20 product gives exact column-dependent bounds at six, including $T<h^{29/50}$ for the rough part of $n-6$ whose labels pass and $u_5\le C^{1/8}h^{181/400}$. The hard profile still survives the resulting limiting size inequalities. [Proof, obstruction and replay](six-seven-bridge.md)

## Start here

1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Keep the hard index-six positions $(2,1,0)$ and generate exact rows from pairs of smooth-power exponents. At high rows in the source box, $Q_0=u_5/2$ is the least positive inverse of $P_5\bmod(P_2/2)$. Determine $P_3$ from the resulting $n-1$, and count actual rows against the cofactor bounds before testing columns. Record a precise height and keep the relaxed profile separate. [Next calculation](six-seven-bridge.md#replay-and-next-calculation)
3. If the bounded row enumeration supplies no new mechanism for the hard six box, apply the quartic three-factor model to the quintic $9\bmod72$ branch as ordered in the [research queue](attack-plan.md#2-transfer-the-methods-selectively).

The [quartic model](quartic-columns.md) and [conic follow-up](quartic-power-pairs.md) exclude the two classes through $10^{1000}$ in an independent replay and exclude unit rough cofactors at all heights. The intermediate growing-cofactor branch remains open. The comparison against [Chhoda's §8 invariant](https://zenodo.org/records/23217290) remains pending because the manuscript could not be fetched by the first source route.

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#1-start-with-one-common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)
- The [quartic exponent checker](../verification/check-quartic-power-pairs.mjs) with argument $1000$ checks 6,947,892 exponent pairs per class through $10^{1000}$. Its four surviving rows all have $Q_0=1$, and the unit-cofactor proof reduces them to the shorter column replay. [Exponent enumeration](quartic-power-pairs.md#enumeration-in-the-exponent-plane)
- The [six-to-seven checker](../verification/check-six-seven-bridge.mjs) checks the explicit degree-20 product, the strict six point profile, all lines and 9,378 conic tuples at the $0.57$ boundary, and, with the three pinned source files, the selected seven leaf and 192 source margins. [Replay instructions](six-seven-bridge.md#replay-and-next-calculation)

## Working frontier

The default queue is $4\to6\to5\to8\to3$. The five-index frontier uses the published computer-assisted closures at seven and nine, whose full independent replays remain outstanding. Use the Phase 1 record for which claims rely on which inputs. [Ordered queue](attack-plan.md#ordered-queue) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
