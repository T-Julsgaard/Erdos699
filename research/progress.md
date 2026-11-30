# Current research progress

**Ready to start.** The next item is the quartic common-column checkpoint at $i=4$, beginning with $n\equiv48\pmod{72}$ and comparing $n\equiv27\pmod{72}$. The research setup and preliminary identities are in place. The first checkpoint remains open. [Research queue](attack-plan.md#1-start-with-one-common-column-model)

## Start here

1. Run `node verification/check-foundations.mjs` from the repository root for the exact arithmetic baseline. The checker uses Node.js built-ins.
2. Read the [quartic calculation and adjacent-row test](attack-plan.md#first-quartic-calculation), then compare them with [Chhoda's quartic analysis, §8](https://zenodo.org/records/23217290) and the [prior fixed-slope restrictions](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/indices_4_5_row_zero).
3. Determine whether the quotient and adjacent-row conditions exclude a specified surviving family at $48\bmod72$. Carry the same test to $27\bmod72$. Track the constraints from low labels, higher digits, and the requirement that the same $j$ works for every active prime. If a family survives, record an exact configuration and the missing constraint. If the formulation is equivalent to an existing one, record the equivalence and use it to pick the next test.

The deliverable for this checkpoint is a short proof note or reproducible calculation covering both residue classes. The decision after the checkpoint is whether to deepen the quartic result, reuse it at five, or compare the obstruction at six with the proof at seven. [Checkpoint and decision criteria](attack-plan.md#first-checkpoint)

## Checks already available

- The independent checker covers the valuation and digit formulas on small rows, and reproduces both finite inputs in Chhoda's large-index argument. It does not check the all-height claims for seven or nine. [Checker](../verification/check-foundations.mjs) · [Verification record](phase-1.md#october-manuscript-audit)
- The queue contains two explicit per-prime controls. Use $(n,i,j,p)=(32,4,10,5)$ for a carry above the low block, and $(26,5,6,5)$ for the full power at the endpoint $p=i$. The repeated-root control is $(n,j)=(27,6)$ in the quartic row $t=2$. [Controls](attack-plan.md#1-start-with-one-common-column-model)
- A scratch calibration checked $n\le10{,}000$ in the two quartic classes, 139 rows per class and 694,583 admissible pairs. No column passed all the full-power low-label tests in that domain. To reproduce it, factor the four numerator terms for each row and test $j\bmod p^{v_p(n-t)}\le t$ for every $p\ge5$ on its term $n-t$. Use this range as a baseline for the model. The useful research test is on the surviving high-height profiles, with actual integer examples and feasible relaxation profiles recorded separately.

## Working frontier

The default queue is $4\to6\to5\to8\to3$. The five-index frontier uses the published computer-assisted closures at seven and nine, whose full independent replays remain outstanding. Use the Phase 1 record for which claims rely on which inputs. [Ordered queue](attack-plan.md#ordered-queue) · [Evidence and limitations](phase-1.md#status-and-evidence)

When resuming after future work, replace the first paragraph and the relevant next steps with the latest checkpoint. Keep details in linked proof or experiment notes so this page stays short enough to read at startup.
