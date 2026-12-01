# The canonical divisor and the quartic invariants

The canonical divisor records the low-block carries exactly at the primes relevant to Problem 699. In the two quartic classes, the numerators of Chhoda's two invariants are the same polynomials used in the common-column bounds. This makes it possible to combine his smooth-prime bounds with explicit extra rough factors from the endpoint group and the higher Lucas digits.

## What the canonical divisor records

For any admissible $i\ge2$, write $k=n-j$ and

$$
T_h=\binom j{i-h}\binom kh,\qquad
c=\gcd_{0\le h\le i}T_h,\qquad q_0=\binom ni/c.
$$

Chhoda's canonical-divisor lemma uses these quantities. Fix $p\ge i$ and $p^e\Vert n-t$ for $0\le t<i$, with $e\ge1$. Put $\delta=1$ if $p=i$, and zero otherwise. The valuation of $\binom ni$ is $e-\delta$. Let $C_{\le e}$ count the levels $1\le f\le e$ with $j\bmod p^f>t$. Then

$$
\boxed{v_p(q_0)=C_{\le e}-\delta\,\mathbf 1_{\{j\bmod p>t\}}.}
\tag{1}
$$

If $r=j\bmod p\le t$, set $s=t-r$ and $\lambda=\min\{v_p(j-r),v_p(k-s)\}$. The sum of the two differences is $n-t$, so $\lambda\le e$. Each falling factorial of length at most $i$ contains at most one multiple of $p$, and for every $h$ at least one of its two factors in $T_h$ contains the distinguished multiple, since $r+s<i$. Thus $v_p(T_h)\ge\lambda-\delta$. Equality holds at $h=0$ or $h=i$ by using the endpoint attaining the smaller valuation. This gives $v_p(q_0)=e-\lambda$. If $\lambda<e$, both valuations equal $\lambda$, so exactly the levels above $\lambda$ fail.

If $r>t$, all $e$ levels fail. If either column has base-$p$ residue at least $i$, one of the endpoints $T_0,T_i$ is a unit. Otherwise the two residues sum to $p+t\ge i$, and one can choose $h=i-r$, with $1\le h<i$, so neither falling factorial contains its multiple of $p$. Again $v_p(c)=0$, which gives $v_p(q_0)=e-\delta$.

For an active prime, (1) shows that $p\nmid q_0$ exactly when $j\bmod p^e\le t$. If $p=i$ and $e=1$, the prime is inactive and (1) is zero in either case. Consequently $q_0$ is supported on primes below $i$ exactly when all active low labels pass. The higher Lucas digits still distinguish that condition from badness. At $(n,i,j,p)=(32,4,10,5)$ the valuation of $q_0$ is zero while $v_5\binom{32}{10}=1$. At $(26,5,6,5)$ the first level passes and the second fails, and $v_5(q_0)=1$. This explains why the full power remains necessary at the threshold prime. [Canonical-divisor lemma, Chhoda §2](https://zenodo.org/records/23217290)

## The two numerators at index four

Use the [quartic column notation](quartic-columns.md). Define $H_1=H-(n-1)$ and $G=(n-1)(n-2)-H$. For the coefficients $a_0,\ldots,a_4$ of the canonical quartic in decreasing order, put $I=a_2^2-3a_1a_3+12a_0a_4$ and $J=72a_0a_2a_4+9a_1a_2a_3-27a_0a_3^2-27a_1^2a_4-2a_2^3$. Direct substitution of $a_r=(-1)^r q_0\binom4r(j)_r/(n)_r$ gives

$$
\begin{aligned}
I&=\frac{72q_0^2 HH_1}{n^2(n-1)^2(n-2)(n-3)},\\
J&=-\frac{864q_0^3H^2H_1}{n^3(n-1)^3(n-2)^2(n-3)},\\
K=J^2-2I^3&=\frac{746496q_0^6H^3H_1^2G}{n^6(n-1)^6(n-2)^4(n-3)^3}.
\end{aligned}
\tag{2}
$$

For the last identity the residual factor is $H(n-3)-H_1(n-2)=G$. Thus $H^2H_1$ is the numerator polynomial of $J$, and $H^3H_1^2G$ is that of $K$. The latter is also the Van Doorn–Rocca quartic certificate after dropping its two factors that depend only on $n$. [Chhoda §8 and archive, `w13/i4_extra_invariants.py`](https://zenodo.org/records/23217290) · [Van Doorn and Rocca, Proposition 4.3](https://erdosproblems.ai/wiki/library/factorials_binomials/van_doorn_rocca_2026_partial_progress_erdos_problem_699/proposition_4_3)

Here $J<0$ and $K>0$. The factor $H^2H_1$ increases with $H$ on the admissible range. So does $H^3H_1^2G$, since $G\ge H>0$, $H_1>0$, and its logarithmic derivative with respect to $H$ is $3/H+2/H_1-1/G>0$. Evaluating at $H=n^2/4$ gives

$$
|J|\le \frac{27q_0^3 n}{2(n-3)(n-1)^3},\qquad
K\le\frac{729q_0^6(3n^2-12n+8)}{4(n-3)^3(n-1)^6}.
$$

These imply $|J|<15q_0^3/n^3$ for $n\ge60$, and $K<729q_0^6/n^7$ for $n\ge40$. For the former, $n^4/((n-3)(n-1)^3)$ decreases and the comparison holds at $n=60$. For the latter, every coefficient of $4(n-3)^3(n-1)^6-n^7(3n^2-12n+8)$ is positive after the substitution $n=x+40$.

## Smooth-prime factors in the two classes

Write $u=Q_0,\ v=Q_3,\ n=3Pu,\ n-3=3Qv$, where $P$ is a power of two in class $48$ and of three in class $27$. Put $\tau=v_2(q_0),\sigma=v_3(q_0)$. The archive's divisors of $J,K$ are

| Class | Divisor of $J$ | Divisor of $K$ |
| --- | ---: | ---: |
| $48\bmod72$ | $3^{2\sigma+1}$ | $3^{3\sigma+3}$ |
| $27\bmod72$ | $27\cdot2^{2\tau+4}$ | $27\cdot2^{3\tau+7}$ |

These follow directly from (2) and the minimum valuation among the $T_h$. For a selected prime write $x=v_p(H),y=v_p(H_1),z=v_p(G),m=v_p(c)$.

- In class $48$, at $p=3$ the needed inequalities are $2x+y\ge m+1$ and $3x+2y+z\ge3(m+1)$. If $3\mid j,k$, $T_1$ gives $m\le x-1$. Otherwise take $j\equiv1,k\equiv2\bmod3$ by symmetry. Then $y=v_3(j-1)$, and $T_0,T_4$ give $m+1\le\min(y,v_3(k-2))\le v_3(n-3)$. The identity $G+H_1=(n-1)(n-3)$ gives $z\ge\min(y,v_3(n-3))$.
- In class $27$, at $p=3$ the needed inequalities are $2x+y\ge3m+1$ and $3x+2y+z\ge6m$. If $3\mid j,k$, the endpoint valuations give $m\le\min(v_3(j),v_3(k))$. When both valuations are one, use the endpoint whose column is $6\bmod9$, which exists since $9\mid n$. When each is at least two, the corresponding column minus three has valuation one. Hence $x\ge2m$ and $x\ge2$. If one column is $1\bmod3$ and the other $2\bmod3$, then $m=0$ because $v_3(n-3)=1$ and the endpoint valuations have minimum zero. In that case $y\ge1$.
- In class $27$, at $p=2$ take $j$ even. Then $x=v_2(j), y=v_2(k-1)$, and exactly one of $x,y$ equals one because $v_2(n-1)=1$. Put $b_0=v_2(n-3)\ge3$. The needed inequalities are $2x+y\ge m+4$ and $3x+2y+z\ge3m+9$. If $x\ge2$, $T_0$ gives $m\le x-2$, and $z=1$ because $H$ has valuation at least two and $(n-1)(n-2)$ has valuation one. If $y\ge2$, $T_4$ gives $m\le y-2$, and $z\ge\min(y,b_0+1)$ from $G+H_1$. For $y\le b_0+1$ this gives $z\ge y$. For $y>b_0+1$, use $m\le v_2\binom n4=b_0-2$ instead.

The [source archive](https://zenodo.org/records/23217290), `w13/i4_global.tex`, already combines these smooth divisors with $u\mid J$ and $q_0\mid U_4$ to give $576u^4<5Q$ and $D_0u^7P<C_0Q^3$, with $(D_0,C_0)=(12288,1)$ and $(8192,9)$ in classes $48$ and $27$. They imply the same bare exponents $4\log_n u+\log_n v\le1$ and $2\log_n u+\log_n v\le2/3$, with stronger constants than the independent [column products](quartic-power-pairs.md) when those products are used only with $g=u,E=1$. The archive also uses the unique inverse of $P\bmod Q$ in its exponent census and contains separate allocation bounds. The independent census in this repository uses its own weaker products and replays a bounded domain.

## Keeping extra rough factors from the actual column

Let $E$ be the endpoint group on $n-3$ and $M$ the middle group on $n-2$, as in the [quartic low system](quartic-columns.md). For each full component $p^e$ of $Q_0$ or $M$, on row $t=0$ or $2$, put $N=(n-t)/p^e$ and $f_p=v_p(N-1)$. On a bad column $N>1$, since the two admissible shifted coordinates after the low block are both positive and sum to $N$. Define

$$
W_0=\prod_{p^e\Vert Q_0}p^{f_p},\qquad
W_2=\prod_{p^e\Vert M}p^{f_p}.
$$

When $f_p>0$, the first $f_p$ quotient digits of $N$ encode one. The full Lucas condition forces the corresponding residue of the quotient of $j$ to be zero or one. The two shifted quotients sum to $N$, so one is a multiple of $p^{f_p}$. Together with the low block this gives $v_p(H)\ge2e+f_p$ on row zero and $v_p(H_1)\ge2e+f_p$ on the middle group of row two.

The numerator $H^2H_1$ already carries $Q_0^4Q_1^3Q_2^2Q_3E$. Canceling the rough denominator of $J$ in (2) therefore gives

$$
u E W_0^2 W_2\mid J,\qquad W_0^3 W_2^2\mid K .
$$

The second divisibility uses the baseline rough numerator orders $(6,6,4,3)$ for $K$, which exactly meet the rough denominator. These displayed factors are prime to the archived smooth divisors. Substituting $q_0=2^\tau3^\sigma$ in the two envelopes gives, for $n\ge60$,

$$
\boxed{576u^4 E W_0^2 W_2<5Q,\qquad
D_0 u^7P W_0^3 W_2^2<C_0Q^3.}
\tag{3}
$$

In the first class use $2^\tau\le P/4,\ 3^\sigma\le3Q$, and in the second use $2^\tau\le Q/4,\ 3^\sigma\le3P$. These follow by directly taking the two valuations of $\binom n4$. Equation (3) recovers the source's row bounds on dropping $E,W_0,W_2$. It exhibits the extra conditional gain from the same column and from a specified higher-digit pattern. The size of either $W$ has no uniform lower bound here. Whether an independent arithmetic constraint can make these gains large enough in the growing-cofactor regime remains unresolved.

Run `node verification/check-canonical-blocks.mjs` from the repository root. It checks (1) against exact orbit content at 694,675 prime instances through $n=240,\ i\le10$, including 15,661 active and 37,946 inactive threshold-prime instances. It checks (2) and the smooth factors on 13,456 quartic pairs, and the two polynomial envelope comparisons. The full-Lucas controls at $p=5$ are $(n,j,t)=(480,25,0)$ with $f_p=1$ and $(1632,126,2)$ with $f_p=2$. They satisfy the corresponding single-prime condition and show the expected extra orders in $J,K$. They impose no condition at the other active primes.
