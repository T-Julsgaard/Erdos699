# Original research queue decision

This preserves the answer that set the first-pass attack order of 1 December 2026. That pass is complete. The [research queue](attack-plan.md) now holds the current ranking, and [current progress](progress.md) identifies the next action.

I’d start with **$i=4$, $n\equiv48\pmod{72}$**. The first question is whether the prime-power conditions from different numerator factors force incompatible constraints on the **same column $j$**. That gives us a concrete test on the smallest unresolved noncubic case and a method we can carry into several others.

### Attack queue

| Order | Target | First question |
|---|---|---|
| 1 | **$i=4$** | Can the two surviving classes modulo 72 be treated by one calculation that gives an explicit stopping bound or eliminates a whole family? |
| 2 | **$i=6$** | Which inequality from the later proof at seven fails at six? Identify one surviving valuation profile and test whether a constraint involving the actual column eliminates it. |
| 3 | **$i=5$** | Does the quartic calculation constrain the growing cofactors in the $9\bmod72$ branch? Move this ahead of six if four immediately provides a usable inequality. |
| 4 | **$i=8$** | Reconstruct why the method closes $20826\bmod88200$, then use it as a control when testing a different constraint on $67376\bmod88200$. |
| 5 | **$i=3$** | Can we uniformly bound the smallest of the three residue groups on $(n-2)/2$? A computable bound would turn this branch into a finite problem using existing results. |

The ordering reflects where we have a specific experiment that could change the next decision. Six has a close comparison at seven. Three has a separate uniformity problem that can move forward whenever we have a concrete lemma to test. [Remaining-case analysis](https://erdosproblems.ai/wiki/research/erdos_699/remaining) · [Cubic reductions](https://erdosproblems.ai/wiki/research/erdos_699/remaining/index_three)

### First calculation

For four, set $H=j(n-j)$ and divide it by the part of $n-1$ supported on primes at least five. Call the quotient $A$. The low Lucas digits give two simple necessary conditions:

- For $n\equiv48\pmod{72}$, $(n-2)/2\mid A(A-1)$.
- For $n\equiv27\pmod{72}$, $n-2\mid A(A-2)$.

In both classes, $n^2-4H$ must be a square. We can combine these constraints with the published quartic invariant, then restore the full Lucas digits on the same $j$. There is also a test that transfers across indices: sufficiently large groups of prime powers on adjacent numerator factors force two rational approximations to $j/n$ to coincide, which is impossible for their allowed offsets. **The first checkpoint is to find out which surviving allocations that test actually eliminates.** A precise surviving configuration is also a useful result because it tells us what the next inequality needs to do. [Chhoda’s quartic analysis](https://zenodo.org/records/23217290) · [Prior fixed-slope restrictions](https://erdosproblems.ai/wiki/research/erdos_699/remaining/details/indices_4_5_row_zero)

Alongside this, I’d replay the seven and nine certificates where we rely on them and use computation to test specific surviving profiles. Every new effective bound should be compared immediately with existing finite coverage so we know whether the two ranges meet. [Certificate replay guide](https://erdosproblems.ai/wiki/research/erdos_699/computations)

I saved the [full research queue](attack-plan.md) in commit `3b55eae`. The arithmetic checker, the new spot checks, and the document links passed. The quartic calculation is a starting point for the attack, and the first checkpoint remains open.
