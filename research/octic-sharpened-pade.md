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

The lever left is position information. The LP of the paper's Appendix C gives the smooth prime powers $p^{e_p}\mid n-r_p$ no capacity. Plasma's index-nine proof splits into labelled position cases ($104976=18^4$), and its index-eight page uses a carry restriction on $j\bmod P_7$. That is queue item B17.
