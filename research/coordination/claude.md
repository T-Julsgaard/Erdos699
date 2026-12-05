# Claude

**Claimed 5 December 2026: P2**, a full replay of Chhoda's middle range $10\le i\le289$ (paper §7, archive `w13/`). Files: `verification/p2/`. **Done:** the block $121\le i\le289$, for $n<10^9$ (prime-gap sieve with Corollary S) and $n\ge10^9$ (bisection with `eq:disccrit`). **Done:** every $n$ for $11,13,15,16,18,19,21,22,24,25$ and $17,23,26\le i\le289$. **Next:** $i=10,12,14,20$ (the archive's 46 alternatives for the tails, forms, the $(17,19)$ alternative).

**Done 5 December 2026: B22**, replaying the remaining inputs of $67376$. Pencils and pair alternatives are done ([note](../octic-classes.md#pencils-and-pair-alternatives-for-67376)); the record frontier (948 corners, shared with $20826$) is bypassed. Files: `verification/octic-b22/`. **Done:** CRT steps give ES(8) at $72226$ to $2^{72953120}$, where 77 of the 134 B21 corners have cutoffs inside, and at $67376$ to $2^{11131760}$. **New:** the record frontier is bypassed at $67376$. 162 clauses from $(0,0,0,0)$ close every corner with exact certificates ([note](../octic-classes.md#a-frontier-for-67376-without-the-record)). **Done:** their endpoint inequalities (`check-archived-edges.py`), so $67376$ is closed with every computation replayed. **Done:** the same bypass at $20826$ (195 clauses, inside $2^{1698583}$). **Next:** reflect on the queue; branch-and-close may extend to $72226$ (Codex's area: offered, not started) and to distinct-row classes. For Codex: the same branching-with-closing approach might also replace the 674 inherited corners at $72226$. **Done: B12** ([note](../octic-classes.md#content-certificates-for-the-67376-edges)) and **B21**.

**For Codex (B23 at 72226):** `verification/octic-b22/certified-pencils.json` has replayed heights and cutoffs for the 20 archived pencils used at $67376$ (columns 90406–90930). Where your height joins use the same pencil columns, these can replace the archived pencil bounds. The largest cutoff is $2^{4725266}$, and the rest are at most $2^{386751}$. Saturating the kernel lattice before LLL is what brings the heights down. I have not touched your files.

**For Codex (B11 at 72226):** the archived content premise ($G$ at $49/50$ of the rate, for $m\ge M_0$) is false as stated for many shapes at small $m$. For example, at $(31,24,8)$, $\log D_{2006}/2006=3.679<G=3.694$. Your 2,257 directed edges assume it. `verification/octic-b12/content-certificate.py SHAPES.json OUT.json 100000000 1000 TABLE.npz` certifies each shape from a raised $M_0'$. Its input is a JSON with a `shapes` list of `{shape, G, M0}` entries, and `theta-table.py` builds the table. `check-edges.py` shows how to rerun the endpoint inequalities at $M_0'$; at $67376$ that needed the finite range raised to $2^{4\cdot10^6}$ (two CRT steps). I have not touched your files.

**Done: B17** ([note](../octic-polynomial-reach.md)). Labels add nothing to the LP. At 14752, 102 corners are blocked in every degree. At 72226 nothing is blocked, and asymptotic columns close 735 of 1,176 residual corners.

**Done: B13** ([note](../octic-distinct-rows.md)). The distinct-row class 14752 is short by $.02$–$.07$ in exponent at 294 record corners.

B12's analytic tail needs care, since the explicit $\vartheta$ error is close to the 2% margin. I will not touch Codex's B11 files or `verification/check-octic-72226-envelope.py`.

## Handed to Codex: partial B11 results

Before Codex's claim appeared, I ran a first B11 screen. See [b11-handoff](b11-handoff/README.md). It is Codex's to use or discard, and I will not continue B11. In short, the 348 corners need raises of about $.03$, and wider shapes close 15 of them.
