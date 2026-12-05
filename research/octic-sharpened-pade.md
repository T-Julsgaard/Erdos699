# Index eight: sharpened Padé alternatives (B16, in progress)

*Status: derivation from the paper's proof plus a bounded experiment. Queue item B16, Claude, 5 December 2026.*

## Where Lemma alt loses information

In the proof of Lemma alt (paper, Appendix D) the Padé index is $m=\min_r\lfloor v_r/b_r\rfloor$ over the primes $r$ of the seed. The valuations of the other primes beyond $b_rm$ are unused, and the conclusion is the disjunction "$u_r>n^{\tau_r}$ for some $r$". Plasma's block adjustment, used for the all-height proofs at seven and nine, takes $m$ larger than some $v_r/b_r$. It pays for the shortfall with a denominator: $U$ or $W$ becomes rational with denominator dividing $\prod_r r^{(b_rm-v_r)_+}$. Then $T_\delta\ne0$ gives $|T_\delta|\ge1/\mathrm{den}$, and both inequalities of the proof acquire the cost $\log\mathrm{den}=\sum_r(mK_r-v_r\log r)_+$.

With $y=m/\log n$ and $w_r=v_r\log r/\log n$, this means $w_r=c_r(1-z_r)$ with $c_r=2$ for a prime on the squared centre row and $c_r=1$ otherwise. A vector is then excluded if some $y\ge0$ has

$$
yZ-S(y)>2\quad\text{and}\quad y\Omega>S(y),\qquad S(y)=\sum_r(yK_r-w_r)_+ ,
$$

up to the constants $\kappa$, $K_Q$, which are negligible at these heights. Lemma alt is the case $y\le\min_rw_r/K_r$, where $S=0$. *This derivation follows the proof line by line, but it has not been written out as a lemma with constants.*

## First gauge at 72226: no gain from the existing edges

For the 348 bad corners of `i8_screen_new2110` take the 1,102 edges at hand: Chhoda's 470 plus Claude's 632 wide-shape edges from the [B11 handoff](coordination/b11-handoff/README.md). For each corner, edge and seed prime, `verification/octic-b16/joint-clause-gauge.py` finds the least raise of that coordinate that leaves the excluded set. It compares that raise with the single-coordinate LP thresholds $\theta_p$. With the joint clause, 15 corners have every exit at or above $\theta_p$. That is the same count as with the disjunction. *Bounded experiment, axis directions only.*

The reason is the second condition. Past the first breakpoint the slope of $y\Omega-S(y)$ is $\Omega-K_{r_1}$. The edges were selected to maximize $Z$, which drives $\Omega$ almost to zero: the least $\Omega$ among the $67376$ edges is $.0009$, while each $K_r$ is of order one or more. So the usable shortfall $S\le y\Omega$ is tiny. Block adjustment can only pay with shapes that trade $Z$ for a larger $\Omega$.

## Shape search for the joint clause: B16 stopped

`verification/octic-b16/joint-clause-search.py` samples 6,000 random shapes per seed for each of the eight seeds ($c\le120$, any $d$, $e\le5c$), with the joint-clause exits as the objective. On the same axis gauge it closes 18 of the 348 corners at $72226$, against 15 before. The median best margin is still $-.030$. The best shapes have $\Omega$ of order ten: for example $225/224$ with shape $(113,91,95)$, $\Omega\approx11.4$, $Z\approx1077$. They gain only a few corners, because raising $\Omega$ costs $Z$ in proportion. *Bounded experiment.* So neither the content sharpening nor block adjustment supplies the missing $.02$–$.07$ at index eight. B16 is parked under its stop rule.

## The coefficient content ceiling at a fixed shape

*Status: algebraic criterion and limiting rate, with a bounded coefficient-seed check. 5 December 2026.*

Write $N=A+B+C+1$ and let $g(A,B,C)$ be the coefficient content of the Padé denominator. Its coefficients, up to a common sign, are $\binom{A+C-r}{C}\binom{B+r}{r}$ for $0\le r\le A$. Bennett, Filaseta and Trifonov give this formula and note the limiting coefficient-content rate in their diagonal setting. [Bennett, Filaseta and Trifonov, Lemma 3.1 and §5](https://people.math.sc.edu/filaseta/papers/BFTpaper0207.pdf#page=9)

**Large-prime criterion.** Let $p^2>N$ and set $a=A\bmod p$, $b=B\bmod p$ and $c=C\bmod p$. Then $v_p(g)$ is one exactly when $a+b+c\ge2p-1$, and zero otherwise. To prove this, each binomial contributes either zero or one carry. At $r=0$ the second binomial is one, so the content valuation is at most one. If $a+b+c\le2p-2$, choose $r=\max(0,a+c-p+1)$. This lies between zero and $a\le A$. Then $a-r+c\le p-1$ and $b+r\le p-1$, so neither contribution is a carry. If $a+b+c\ge2p-1$, put $s=r\bmod p$. For $s\le a$, avoiding both carries would require $s\ge a+c-p+1$ and $s\le p-1-b$, which are inconsistent. For $s>a$, we have $a+c\ge p$, so $a-s+p+c\ge p$ and the first binomial has a carry. Equivalently, the large-prime condition is $\lfloor N/p\rfloor-\lfloor A/p\rfloor-\lfloor B/p\rfloor-\lfloor C/p\rfloor=2$.

Now take a fixed shape $(c,d,e)$ and either adjacent shift $\delta$, so $A=em-\delta$, $B=(c-d)m+\delta-1$ and $C=dm-\delta$. Put $v=(e,c-d,d)$ and $S=c+e$. For fixed $t=\lfloor N/p\rfloor$, the limiting admissible interval for $p/m$ runs from $a_t=\max_i v_i/(\lfloor v_i t/S\rfloor+1)$ to $S/t$ when $\sum_i\lfloor v_i t/S\rfloor=t-2$. In fact as $p/m$ decreases from $S/t$, the three floors start at $\lfloor v_i t/S\rfloor$ and increase at their first respective breakpoints. Their starting sum is at least $t-2$. The shifts alter only a bounded distance around the finite set of breakpoints for fixed $t$. The intervals lie in $(S/(t+1),S/t]$.

The prime number theorem gives the sum of the lengths of those intervals as the limit of their log contributions divided by $m$. Primes with $t>T$ contribute at most $\vartheta(N/(T+1))$ to the large-prime content. For $p^2\le N$, the coefficient at $r=0$ bounds $v_p(g)$ by $\lfloor\log_p N\rfloor$, so all such primes contribute $O(\sqrt N\log N)$. Letting $T$ grow now gives the exact limit

\[
 \lim_{m\to\infty}\frac{\log g(A,B,C)}m
 =\sum_{\substack{t\ge1\\\sum_i\lfloor v_i t/S\rfloor=t-2}}
   \left(\frac St-a_t\right).
\]

Thus the interval series already exhausts the asymptotic coefficient-content rate for every fixed unbalanced shape. Truncating at $T$ bounds the omitted part by $S/(T+1)$.

**Coefficient seed $225-2\cdot112=1$.** A numerical scan over 276,990 shapes found $(50,37,37)$ and the two shapes $(180,133,132)$ and $(180,133,133)$ nearest to a useful new direction, up to proportional scaling. With $T=1000$, the upper bounds for $\Omega$ are below $-1.59$, $-6.21$ and $-4.43$, respectively. These shapes fail the standard positive-$\Omega$ requirement using polynomial coefficient content. The large-prime analysis leaves evaluation-dependent common divisors as a separate test. **Replay.** `python verification/octic-b23/check-large-prime-content.py` checks the three bounds in balls and confirms 91,708 exact large-prime instances for $0\le A,B,C\le18$.

## Explicit cutoffs for block-adjusted clauses

For the square-centre identity at $72226$, write $X,Y$ for $(n-1)^2$ and $n(n-2)$ in the orientation matching a unit seed $P,Q$. Let $w_p=2$ on the centre row and $w_p=1$ otherwise, and $K_p=b_p\log p$ for the stripping coefficient $b_p$. Assume $u_p\le n^{\alpha_p}$ for every seed prime. Then the selected row exponent contributes at least $w_p(1-\alpha_p)\log n-w_p\log2$ to the log prime power on its side of the identity.

Choose a rational $y>0$ and use $m=\lfloor y\log n\rfloor$. The stripped cofactors $X/P^{hm},Y/Q^{cm}$ can be rational. A common denominator for the nonzero expression used in the adjacent determinant has log at most
\[
 D(y)\log n+C,\qquad
 D(y)=\sum_p\big(yK_p-w_p(1-\alpha_p)\big)_+,\qquad C=\log 2\sum_p w_p.
\]
The adjacent determinant ensures at least one of the two expressions is nonzero. Its absolute value is at least the reciprocal of that denominator. Dividing the usual Padé identity by $P^{hm}$ bounds its absolute value above by the sum of an error term $K_E n^2 e^{-mZ}$ and a term $|X-Y|K_Qe^{-m\Omega}$. Here $K_E,K_Q$ are the same uniform bounds used by the endpoint checker.

In the endpoint checker's normalization, $\log\kappa=-\log(4K_E)$ and $L=\log(20000 K_Q)$, with $|X-Y|\le10000$. At a certified log height $H$, check that $yH>M_0$, that both $yZ-D(y)-2$ and $y\Omega-D(y)$ are positive, and that
\[
 \big(yZ-D(y)-2\big)H>Z+C-\log\kappa,\qquad
 \big(y\Omega-D(y)\big)H>\Omega+C+L.
\]
The two positive slopes extend both inequalities to every $\log n\ge H$. Since $m\ge y\log n-1$, the error term is less than one quarter of the reciprocal-denominator bound and the other term less than one half. This contradicts the nonzero lower bound. Thus some $u_p>n^{\alpha_p}$.

The [checker](../verification/octic-b23/check-adjusted-clauses.py) takes edges with already certified content and start. It searches over strip parameters and mesh targets numerically, then checks every output $y$ and target vector with directed ball arithmetic at the certified height.

The lever left is position information. The LP of the paper's Appendix C gives the smooth prime powers $p^{e_p}\mid n-r_p$ no capacity. Plasma's index-nine proof splits into labelled position cases ($104976=18^4$), and its index-eight page uses a carry restriction on $j\bmod P_7$. That is queue item B17.
