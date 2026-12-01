# Current research progress

**The quartic checkpoint is complete.** The same-column low labels give an exact divisibility and square system and imply two weighted cofactor bounds. They exclude both classes through $10^{1000}$ in an independent replay and exclude unit rough cofactors at all heights. They also force quantitative carries at both selected smooth primes. The intermediate growing-cofactor branch remains open. The active item is now the comparison of six with seven. [Column model](quartic-columns.md) · [Conic, carries and exponent replay](quartic-power-pairs.md)

## Start here

1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Compare the profile $(r_2,r_3,r_5)=(2,1,0)$ at six with the position-sensitive witnesses at seven. Reconstruct the exact degree-twelve carry inequality and one rational seven witness, then identify the specific clause and numerical gap when the seventh numerator row is removed. [Research queue](attack-plan.md#2-transfer-the-methods-selectively)
3. Use the quartic relationship between exact residue groups and smooth carries to test the first surviving six profile with actual column data. Keep the reported completion at seven distinct from the locally replayed checks.

Six comes next because the quartic high-height enumeration leaves only the unit branch in its finite domain, whereas exact growing cofactor profiles still survive the algebraic bounds. The quartic comparison against [Chhoda's §8 invariant](https://zenodo.org/records/23217290) remains pending because the manuscript could not be fetched. Its existing bounds were not counted as coverage for our replay.

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#1-start-with-one-common-column-model)
- The [quartic checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on 694,583 pairs through $n=10{,}000$. Run it with argument $100000000$ to replay the larger check. In that scan 4 rows in the $48$ class and 7 in the $27$ class pass the new row bound. None has a column passing the first three low-label rows. [Domain, counts and quotient controls](quartic-columns.md#exact-bounded-calculation)
- The [quartic exponent checker](../verification/check-quartic-power-pairs.mjs) with argument $1000$ checks 6,947,892 exponent pairs per class through $10^{1000}$. Its four surviving rows all have $Q_0=1$, and the unit-cofactor proof reduces them to the shorter column replay. [Exponent enumeration](quartic-power-pairs.md#enumeration-in-the-exponent-plane)

## Working frontier

The default queue is $4\to6\to5\to8\to3$. The five-index frontier uses the published computer-assisted closures at seven and nine, whose full independent replays remain outstanding. Use the Phase 1 record for which claims rely on which inputs. [Ordered queue](attack-plan.md#ordered-queue) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
