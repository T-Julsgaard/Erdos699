# Index eight: how far the distinct-row classes are from the row-only LP

*Status: bounded experiment (floating-point LP screen). Queue item B13, 5 December 2026.* Of Chhoda's 127 open classes at index eight, 119 put $2,3,5,7$ on four different rows ([pattern script](../verification/check-octic-class-patterns.py)). This note measures, for one of them, how far the record frontier lies from what row-only polynomial columns can certify.

## The class 14752

The class $14752\bmod88200$ has rows $(0,1,2,3)$ for $(2,3,5,7)$. Take the record frontier for these rows in `weighted89_eight_postquad_frontier.json`: 466 corners satisfying every Padé alternative available in the record. Run the LP of the paper's Appendix C at each corner, with the 90,933-column pool stored in the $67376$ screen. That pool has covers at all 36 points $(s,r-s)$ with $r\le7$, so it does not depend on the class. Here $c_r(z)=\max(0,1-\sum_{r_p=r}(1-z_p))$, which for distinct rows is simply $z_p$ on the row of $p$ and $1$ on rows $4$–$7$.

- 172 corners get $\Gamma>0$, and 294 get $\Gamma\le0$ for every column of the pool.
- For each failing corner, the least uniform raise $\delta$ of all four coordinates that gives $\Gamma(z+\delta)>0$ is: minimum $.0015$, median $.021$, 90th percentile $.049$, maximum $.066$.
- Raising a single coordinate needs more, typically $.025$–$.2$ at the corners sampled.

So the missing inequality at $14752$ is a set of Padé alternatives about $.02$–$.07$ stronger than the record's. The deficit is a few hundredths in exponent, uniformly across the failing corners.

## Comparison with the square-centre classes

At $72226$ the same LP leaves 348 corners after Chhoda's 470 edges. The single-coordinate raises they need have medians near $.03$ ([Claude's B11 handoff](coordination/b11-handoff/README.md); Codex's B11 and B14 in the [octic note](octic-classes.md)). Wider Padé shapes from the same eight seeds close only 15 of them. At $67376$ the 58 failing corners needed only the borrowed pair alternatives (B5). Both kinds of open class are therefore short by a few hundredths. Neither more shapes from the same seeds nor more row-only columns visibly supply that. Plasma's guide states the all-degree curve obstruction for row-only interpolation at index eight, and this is consistent with it.

## What could supply the gap

The thresholds of Lemma alt grow with the content rate $\gamma$ and with how well the approximant's index is matched to the height. At seven and nine, Plasma's all-height proofs strengthen exactly these: a block adjustment lemma lowers the prime-power denominator cost by taking the Padé index below nominal, and sharper Chebyshev estimates enlarge the coefficient gcd. If those sharpenings raise index-eight thresholds by $.02$–$.07$, the LP could close classes of both kinds. Measuring that gain is queue item B16.

**Replay.** `python verification/check-octic-distinct-rows.py POOL FRONTIER "[0,1,2,3]"`, where POOL is `w14/own/i8_screen_n67376all.json` and FRONTIER is `w14/weighted89_eight_postquad_frontier.json` from the archive. It takes about 15 minutes. [Script](../verification/check-octic-distinct-rows.py)
