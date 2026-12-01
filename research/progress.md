# Current research progress

**The first quartic checkpoint is complete.** In both classes the low labels for the same column give an exact two-divisibility and square system. It implies $Q_0^4Q_3E<n/15$ at $48\bmod72$ and $Q_0^4Q_3E<n/7$ at $27\bmod72$, where $Q_t$ is the part of $n-t$ supported on primes at least five and $E$ is the endpoint group on $n-3$. This excludes a growing-cofactor size range at all heights. It leaves a residual branch and establishes no last row. [Proof and bounded checks](quartic-columns.md)

## Start here

1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Read the [cofactor exclusion and exact row equation](quartic-columns.md#a-cofactor-exclusion-at-every-height). Write $n/3=Pu$ and $(n-3)/3=P'v$. A candidate must have $u^4E<P'$, so each exponent pair has at most one possible $u$, the least positive inverse of $P$ modulo $P'$. Enumerate those pairs in a stated higher-height domain. Track actual rows separately from growth profiles, and test which rows also meet the known product bound on $uv$.
3. Compare the remaining growth ranges with [Chhoda's quartic invariant, §8](https://zenodo.org/records/23217290) when the manuscript is accessible. The [fixed-slope and adjacent-row source](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/indices_4_5_row_zero.md) was read and compared. The full Zenodo manuscript could not be fetched during the first checkpoint.

The power-pair enumeration is the next quartic test because the new bound leaves at most one candidate per pair. If it reveals only the known small-cofactor obstruction and supplies no new inequality, the next queue item is the comparison of six with seven. [Transfer criteria](attack-plan.md#2-transfer-the-methods-selectively)

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#1-start-with-one-common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)

## Working frontier

The default queue is $4\to6\to5\to8\to3$. The five-index frontier uses the published computer-assisted closures at seven and nine, whose full independent replays remain outstanding. Use the Phase 1 record for which claims rely on which inputs. [Ordered queue](attack-plan.md#ordered-queue) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
