# Research queue for Erdős Problem 699

Start with the two surviving quartic classes and a common-column calculation that also applies at six and eight. The aim of the first cycle is an effective exclusion of one specified family, or a precise obstruction that tells us which input would have to improve. The same exact representation gives a way to verify a counterexample if one is found. The five-index working frontier is $\{3,4,5,6,8\}$. This uses the later computer-assisted claims for seven and nine, whose full replays remain outstanding. [Phase 1 record](phase-1.md) · [Later proof map][Completed]

See [current progress](progress.md) for the next checkpoint and [the original decision](queue-decision.md) for the rationale behind the order below.

## What counts as progress

- **A proof step** eliminates a defined residue or valuation branch at all heights, or gives an explicit stopping bound and a viable way to check the residual range. Keep the two obligations visible. Ineffective finiteness establishes a structural result and gives no stopping rule for a search.
- **A computational result** gives an exact input domain, a checkable coverage argument and enough information to replay it. Directed interval arithmetic and rational certificates can validate discovered inequalities. A sample or a bounded solver run is evidence about its stated domain.
- **A failed approach** should leave something reusable, such as a realizable low-digit example, a relaxation that admits a specific profile, an all-degree lower bound, or a height gap between an analytic theorem and a finite certificate. Note which hypotheses produced the obstruction.

## Ordered queue

| Order | Question | First deliverable | Where to go next |
| --- | --- | --- | --- |
| 1 | Can the two quartic classes constrain the same column tightly enough for an effective proof? | One exact common-column model for $n\equiv27,48\pmod{72}$ and a comparison against the published restrictions. | Continue a branch that yields an exponent saving, a finite family of explicit curves, or a uniform bound. Carry any reusable constraint to six or five. |
| 2 | Which part of the proof at seven fails at six? | An exact comparison for one surviving cofactor profile, naming the missing inequality and the size of the gap. | Pursue a repair that changes the surviving profile. If the obstruction persists for all row-only polynomials, retain the specific profile and test actual column data. |
| 3 | Can the quartic argument transfer to the quintic case? | Apply the successful or best-tested quartic constraint to the two classes modulo 72, beginning with the growing-cofactor branch at $9\bmod72$. | Advance this item ahead of six if the quartic calculation immediately gives a usable joint inequality. |
| 4 | Can we eliminate one of the difficult four-prime patterns at eight? | Explain why the certificate for $20826\bmod88200$ succeeds and test a different constraint on $67376\bmod88200$. | Generalize to other classes only once the witness or failure is understood on these comparison cases. |
| 5 | Can we prove uniform control of a cubic residue group? | An exact formulation that jointly uses $n-1$, $n-2$, and the column, with a specific quantity to bound. | An effective bound on the smallest group would complete a finite reduction. A theorem excluding a large family of allocations would be a useful partial result. |

Two tasks run alongside this order. Check the portions of the existing certificates that each new argument relies on, and use the exact column model for a bounded, targeted counterexample search when it can distinguish between proposed mechanisms. The cubic case can advance independently when there is a specific uniformity lemma to test. [Remaining cases][Remaining] · [Certificate replay guide][Replays]

## 1. Start with one common-column model

For fixed $n,i$, factor the short numerator row $n,n-1,\ldots,n-i+1$. A prime $p\ge i$ is **active** if it divides $\binom ni$. It occurs in a unique row $n-t$. Use the full power $P=p^{v_p(n-t)}$, even when $p=i$ is prime. In that case subtract one from the exponent to decide activity, and retain $P$ to constrain the column once the prime is active.

Write $n=PN+t$ and $j=PJ+r$ with $0\le r<P$. For every active $p$, Lucas's theorem gives the exact equivalence

$$
p\nmid\binom nj
\quad\Longleftrightarrow\quad
0\le r\le t\quad\text{and}\quad
p\nmid\binom NJ.
$$

The low condition selects a residue label, and the quotient condition checks all remaining base-$p$ digits. Use CRT with the admissible column interval, maintaining the same $j$ throughout. Compare with direct gcd and an independent carry implementation on small rows. Two per-prime controls exercise different errors. At $(32,4,10)$, $p=5$ passes the low condition and fails the quotient condition. At $(26,5,6)$, the active prime $p=i=5$ passes modulo $5$ and fails modulo the full power $25$. Higher-digit conditions have already been studied at five. The question here is whether the conjunction across primes gives an additional restriction. [Phase 1 arithmetic](phase-1.md#how-the-mathematics-fits-together) · [Existing higher-digit analysis][QuinticDigits]

### First quartic calculation

For $i=4$ define $Q_t$ to be the part of $n-t$ supported on primes at least $5$, and put $H=j(n-j)$ and $D=n-2j$. The low conditions imply

$$
Q_0^2\mid H,\qquad Q_1\mid H,\qquad Q_2\mid H(H-1),\qquad Q_3\mid H(H-2),\qquad D^2=n^2-4H.
$$

Indeed, an active prime-power component of $Q_t$ gives $H\equiv r(t-r)$ with $0\le r\le t$, and at $t=0$ both $j$ and $n-j$ are multiples of that component. Put $A=H/Q_1$. The two quartic classes simplify as follows.

| Row class | $Q_1$ | $Q_2$ | Necessary condition |
| --- | --- | --- | --- |
| $n\equiv48\pmod{72}$ | $n-1$ | $(n-2)/2$ | $Q_2\mid A(A-1)$ |
| $n\equiv27\pmod{72}$ | $(n-1)/2$ | $n-2$ | $Q_2\mid A(A-2)$ |

In the first class $Q_1\equiv1\pmod{Q_2}$. In the second $2Q_1\equiv1\pmod{Q_2}$ and $Q_2$ is odd. Also $Q_0^2\mid A$ since $Q_0$ and $Q_1$ are coprime. Start with $48\bmod72$ because the quotient equation is simpler, and carry the same calculation over to $27\bmod72$ to see which conclusions are structural. Combine the square condition with the published quartic invariant and the equation in the growing cofactors of $n$ and $n-3$. Keep the original $j$-labels available when using $H$, since it identifies $j$ and $n-j$ and can lose prime-power information at repeated roots. For example, $(n,j)=(27,6)$ gives $H\equiv1\pmod{25}$ for row $t=2$, but $j\bmod25=6$ fails the label test. This is a proposed formulation for comparison with existing bounds, with no novelty claim. [Chhoda, §8][Chhoda] · [Previous fixed-slope restrictions][QuarticSlopes]

### An adjacent-row test

Within a row $n-t$, group the active prime powers sharing a label $r$. Their product $R$ divides both $j-r$ and $n-t$. Write $j=RJ+r$, $n=RN+t$ for that group. The bounds on $j,r,t$ give $0\le J/N\le 1/2$ and $|j/n-J/N|\le t/n$. For groups from two different rows $t,s$, with quotients $J/N$ and $J'/N'$, this implies

$$
|JN'-J'N|\le \frac{(t+s)NN'}{n}.
$$

If the right-hand side is below one, the integer on the left vanishes. The common slope is $(r-r')/(t-s)$, so there are only finitely many slopes in this branch. For adjacent rows an integer slope in $[0,1/2]$ must be zero, contradicting $j>i$. First test whether this excludes allocations in the surviving quartic profiles. Then test the same inequality at six and eight, where an argument using only row valuations misses the distribution over labels. Many balanced groups may evade the test. A useful outcome is a joint restriction that can be fed back into a cofactor or interpolation certificate. [Prior column constraints at six][SixCarries] · [Prior column constraints at eight][EightCarries]

## 2. Transfer the methods selectively

**Six from seven.** Keep the two known obstructions distinct. Chhoda's class $352\bmod1800$ has a specific product identity that cannot supply the needed size bound at its feasible exponent vector. Plasma's profile with $(r_2,r_3,r_5)=(2,1,0)$ exposes a high-residue branch and a row-only degree obstruction. Start with that latter profile. Reproduce the corresponding inputs and an exact rational certificate from seven, and ask which clause is missing at six. An improvement needs to exclude some part of the remaining feasible region, for example through a clause tying two carries to the column. A larger catalogue of curves leaves an all-degree degree obstruction in force at the same capacities. [Chhoda, Appendix B][Chhoda] · [Six carry conditions][SixCarries] · [Six degree obstruction][SixDegree] · [Seven and nine replays][Replays]

**Five from four.** Compare the normalized equations with the published higher-digit constraints on the rational slope $j/n$. In the difficult $9\bmod72$ branch, the numerator and denominator of that slope can both grow. First ask whether a shared column condition gives a new uniform inequality there or confines the solutions to fixed curves. Apply effective $S$-unit or Runge methods once the coefficient or curve hypotheses are actually met. Logarithm estimates with constants depending on growing cofactors reproduce the known obstacle. [Quintic cofactor range][QuinticCofactors] · [Higher-digit analysis][QuinticDigits] · [Runge criterion][Runge]

**Eight from nine and from a successful eight class.** Reconstruct the certificate for $20826\bmod88200$ as a positive control for a search over identities. At $67376\bmod88200$, compare the inequalities that fail with the published Padé seed limitations. In the separate all-degree obstruction, test whether actual seven-adic column overlap shrinks the allowed cofactor profile. Use exact symbolic algebra and rational LP or SAT certificates, with a finite encoding justified before any all-height conclusion. [Chhoda, §8][Chhoda] · [Eight carry condition][EightCarries] · [Eight degree obstruction][EightDegree]

## 3. Treat the cubic case as a uniformity problem

Use the audited version of the cubic reduction $n=2^h u$ with $u$ odd. Chhoda reports $h\ge61$ for a bad pair, and a later Left to Solve note reports $n>10^{23}$. The strong structural restrictions are the two labels on the active part of $n-1$ and the three nonempty groups $C_0,C_1,C_2$ on $(n-2)/2$. The known arguments already give effective finiteness in branches with a bounded $C_r$ and in specified ranges near the ends of the column interval. They leave the interior where all groups grow. Treat rational $abc$ as a guide to which size or radical relation would be enough. [Cubic reductions][Cubic] · [Conditional finiteness][CubicABC] · [Chhoda archive][Chhoda] · [Later notes][LTS]

First combine the grouped congruences across $n-1$ and $n-2$ with the adjacent-row test, treating a possibly inactive factor of three separately. Use the existing exact inequalities to determine which allocations the test leaves. The next target is an effective bound on $\min(C_0,C_1,C_2)$ in one specified residual family, or a uniform exclusion of that family through the higher-digit or cubic identities. Use integral-point algorithms on fixed curves produced by the reduction. A sweep of a growing family of curves with no uniform bound would leave the original obstruction.

## 4. Verification and search alongside the proofs

- **Audit in dependency order.** Use the documented quick checks to understand the seven and nine certificate interfaces, followed by the full replay for the proof pieces used in the active item. Track full witness regeneration separately from endpoint checks. For Chhoda's middle range, group checks by argument and start with the narrow margins at ten and thirteen. Retire a claimed range only to the extent its proof and inputs are verified. If an issue affects an all-height closure, identify the affected branch and put it back in the queue. [Certificate guide][Replays] · [Chhoda's release][Chhoda]
- **Search where the result will teach us something.** Generate rows in surviving residue classes from prescribed prime-power valuations and sample around specific cofactor profiles. For each stage report the number of rows or columns it eliminates. Separate actual integer rows from feasible vectors in a relaxation. Use a sample to test the marginal contribution of higher digits or a new inequality. A reported height already covered by an existing certificate is useful for calibration, with the original certificate retained as the coverage evidence. [Lee's exact search][Lee] · [Phase 1 case table](phase-1.md#cases-from-three-through-nine)
- **Make a counterexample easy to review.** For a surviving triple, exhibit complete factorizations of the short numerator factors with primality evidence. Account for $v_p(i!)$ and give an exact Lucas digit check for every active prime, showing that every digit of $j$ is at most the corresponding digit of $n$. An independent implementation should verify the factorization, the threshold including $p=i$, and the digit certificates.
- **Close finite ranges with certificates.** For a new effective tail, compare the numerical endpoint with the existing finite coverage immediately. For any gap, estimate the number of CRT cells or intervals and validate how an interval is excluded before attempting a full run. Use integer bounds or directed intervals with a documented error bound. Large endpoints alone say little about the cost. [Finite and infinite join examples][Completed]
- **Formalize stable interfaces first.** Useful Lean targets are the exact low-block/quotient equivalence, the prime endpoint $p=i$, the adjacent-row inequality, and the correctness of a simple witness checker. Pin Lean and Mathlib and record the precise theorem and axiom output. Exploratory SMT, symbolic algebra and automated conjecture generation can propose constraints. Exact certificates or mathematical proofs carry the conclusion. [Mathlib Lucas][Lucas] · [Left to Solve reduction][LTSRoot]
- **Use the #961 route when its threshold fits.** A prime above $j$ in the last $i$ numerator factors is a sufficient witness. The condition $f(j)\le i$ guarantees one and can close some growing-index regimes. It eventually fails for fixed $i$, and the common-column work targets primes at most $j$ as well. [Bridge audit and proof](phase-1.md#what-the-sylvesterschur-bridge-gives)

## First checkpoint

Produce one short note or reproducible check for the quartic model. It should show which constraints follow from low digits alone, which use the quotient or both adjacent rows, and what happens in the two residue classes. The outcome should be an explicit eliminated family, a precise surviving configuration, or an equivalence with a previously tried system. Record the exact statement, source section, status and next discriminating test for each branch. Read that record before switching perspectives so the next attempt starts from the strongest available restriction.

[Completed]: https://erdosproblems.ai/wiki/research/erdos_699/proofs
[Remaining]: https://erdosproblems.ai/wiki/research/erdos_699/remaining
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
