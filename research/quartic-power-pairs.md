# Quartic power pairs and the smooth-prime carries

Use the [quartic column notation](quartic-columns.md), in particular $u=Q_0,\ v=Q_3,\ B=Q_2/M,\ I=v/E$. The two classes $n\equiv48,27\pmod{72}$ have $Q_1Q_2=(n-1)(n-2)/2$. The bounds below apply to the low conditions alone. No condition on the higher digits of the rough primes is needed.

## The complementary conic divisor

Set

$$
G=(n-1)(n-2)-H=j^2+jk+k^2-3(j+k)+2,\qquad
C=G/Q_1=2Q_2-A.
$$

This is the conic in Van Doorn and Rocca's degree-17 quartic certificate. Tracking individual row labels in this factor gives

$$
Q_1 B I\mid G,\qquad B I\mid C.
\tag{1}
$$

The $Q_1$ and $B$ factors divide both $H$ and $(n-1)(n-2)$. At an interior component $R\mid I$ in row three, $H_1\equiv0\bmod R$ and $n\equiv3\bmod R$, so $H\equiv2\equiv(n-1)(n-2)\bmod R$. The rough factors from the three rows are pairwise coprime. The product $H^3H_1^2G$ below is exactly their certificate with the two factors depending only on $n$ removed. The factorization lets us use the full rough parts of the two known linear rows in place of a uniform degree estimate. [Van Doorn and Rocca, Proposition 4.3](https://erdosproblems.ai/wiki/library/factorials_binomials/van_doorn_rocca_2026_partial_progress_erdos_problem_699/proposition_4_3)

In fact, write $g=\gcd(n,j)$. Then $g^2\mid H$; $g$ is coprime to $Q_1,Q_2,Q_3$ since any common prime would divide $1,2$, or $3$ while being at least five. Thus the first equation of the column model holds with $g$ in place of $u$. Combine it with $M^2 I\mid A-c_1$ and (1) to obtain

$$
g^2 Q_2^2 v I\mid A(A-c_1)C.
$$

All three factors on the right are positive. Using $H\le n^2/4,\ H_1\le(n-2)^2/4$ and $C<2Q_2$ gives

$$
g^2 v I
< \frac{c_1^2 c_2\,n^2(n-2)}{8(n-1)^2}
<\begin{cases}
n/4 & n\equiv48\pmod{72},\\
n/2 & n\equiv27\pmod{72}.
\end{cases}
\tag{2}
$$

The earlier bound $g^4 v E<n/C_1$ holds with $C_1=15$ or $7$ by the same substitution of $g$ for $u$. Multiplying it by (2) and using $EI=v$ proves

$$
\boxed{K(g^2 v)^3<n^2,\qquad
K=\begin{cases}60 & n\equiv48\pmod{72},\\14 & n\equiv27\pmod{72}.\end{cases}}
\tag{3}
$$

With $g\ge u$, this gives the exponent restriction $2\log_n u+\log_n v<2/3$, alongside $4\log_n u+\log_n v<1$. It rules out a range that satisfies the older $uv<4n^{5/6}$ constraint. For instance, the size conditions $u\ge n^{1/10}$ and $v\ge n^{1/2}$ suffice for exclusion; their lower corner passes the older exponent constraint and also passes the $u^4 v$ constraint with $E=1$. These comparisons concern relaxed size profiles.

## Carries at both selected smooth primes

For clarity, write $n/3=P u,\ (n-3)/3=P'v$, where $P=p^a$ and $P'=q^b$. Here $(p,q)=(2,3)$ in the $48$ class and $(3,2)$ in the $27$ class. The exponents in this notation follow the positions of the powers. Define

$$
L=\max_{0\le r\le3}\gcd(P',j-r),\qquad g'=g/\gcd(g,q).
$$

Since $v_q(n)\le1$, $g'$ is coprime to $L$. Choose a label $r$ attaining $L$. If it is an endpoint, $L\mid H$ and we may multiply $E$ by $L$ in the divisibilities. If it is interior, $L\mid H_1,G$ and we may multiply $I$ by $L$. All size estimates still hold with $g'$ and $vL$ in place of $g$ and $v$, since $L$ is also coprime to the rough groups. Therefore

$$
K(g'^2 vL)^3<n^2,\qquad
\frac{P'}{L}>\frac{K^{1/3}(n-3)g'^2}{3n^{2/3}}>\frac12 g'^2 n^{1/3}.
\tag{4}
$$

The last comparison uses $n\ge27$ and $K\ge14$. In particular $j\bmod P'>3$. It also follows from (3) and $\gcd(P,j)\le g/u$ that

$$
\frac{P}{\gcd(P,j)}\ge\frac{n}{3g}>
\frac{K^{1/6}}3n^{2/3}\sqrt v .
\tag{5}
$$

For $p$, every level $f$ with $\gcd(P,j)<p^f\le P$ has $j\bmod p^f>n\bmod p^f=0$. For $q$, every level with $L<q^f\le P'$ has $j\bmod q^f>n\bmod q^f=3$. The latter equality uses $L\ge3$ when $q=3$ and $L\ge4$ when $q=2$, because the four labels cover the residues modulo 3 or 4. Kummer's level formula therefore gives

$$
p^{v_p\binom nj}\ \ge\ \frac{P}{\gcd(P,j)},\qquad
q^{v_q\binom nj}\ \ge\ \frac{P'}{L}.
$$

These are forced carries at primes below the threshold four. They constrain the smooth overlap and do not give a common prime at least four. The relevant comparison at six is the [known forced-carry result](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_6_carry_constraints.md).

## All-height closure when one rough cofactor is one

Suppose $u=1$. In the $48$ class, $3^b\Vert2^a-1$ implies $a$ is even and $b=1+v_3(a/2)$. In the $27$ class, $2^b\Vert3^a-1$ with $b\ge3$ implies $a$ is even and $b=2+v_2(a)$. These valuation formulas follow by factoring the differences of powers, or by the lifting-the-exponent lemma. In both cases $P'\le4a$, so $v=(n-3)/(3P')\ge(n-3)/(12a)$. Inserting this in (3) gives

$$
n<\frac{(27a/2)^3}{14}<200a^3.
$$

Here $n-3\ge 8n/9$. The inequality $2^a>200a^3$ holds for $a=24$ and persists as $a$ increases since $2>(25/24)^3$. As $n\ge2^a$, we have $a\le23$ and $n<2{,}500{,}000$.

If $v=1$ in the $48$ class, $2^a\mid3^b+1$ with $a\ge3$ is impossible by reduction modulo 8. In the $27$ class, $3^a\Vert2^b+1$ implies $b$ is odd and $a=1+v_3(b)$. Hence $P\le3b$ and $u\ge n/(9b)$. The bound $u^4<n/7$ gives $n^3<(9b)^4/7$, in particular $n<(9b)^2$. Since $n>2^b$ and $2^b>(9b)^2$ for every $b\ge24$, this again gives $n<2{,}500{,}000$.

The [column scan](quartic-columns.md#exact-bounded-calculation) covers these finite ranges in both classes and finds no column passing the first three low-label rows. Thus the two classes with $u=1$ or $v=1$ are excluded at every height, using (1)–(3) and the bounded replay. This only handles a specified part of the small-cofactor regime; a previous method using $p$-adic logarithms gives effective finiteness for arbitrary fixed polylogarithmic bounds. [Effective small-cofactor argument](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/small_cofactors_effective.md)

## Enumeration in the exponent plane

For a prescribed height $N$, the integer ranges are $P\le N/3$ and $P'\le(N-3)/3$, with the class-specific minimum exponents. The first column bound gives $u^4<P'$, so only the least positive inverse of $P\bmod P'$ can occur. The [checker](../verification/check-quartic-power-pairs.mjs) generates that inverse by division by $p$ modulo $P'$ at each step. For each inverse within the fourth-root cutoff it constructs $n=3Pu,\ v=(Pu-1)/P'$ and verifies the row class, height and exact prime-power valuations. The comparisons are exact integer tests. The older rough-product test uses $(uv)^6<4^6 n^5$, and (3) uses $K(u^2v)^3<n^2$.

Replay from the repository root with `node verification/check-quartic-power-pairs.mjs 1000`. This checks every exponent pair at height $10^{1000}$; the CLI argument is the decimal height exponent. With argument $8$, the independent exponent enumeration reproduces the four and seven row-bound survivors from the row scan through $10^8$.

| Class | Exponent pairs | Exact rows with $u^4<P'$ | After the first column bound | Also older $uv$ bound | Also (3) | Both cofactors greater than one |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $48\bmod72$ | 6,947,892 | 1,666 | 554 | 7 | 1 | 0 |
| $27\bmod72$ | 6,947,892 | 1,048 | 1,048 | 13 | 3 | 0 |

Every row passing both column bounds in this domain has $u=1$ and belongs to the unit-cofactor exclusion. The largest such rows are $192$ and $19{,}683$, respectively. Thus the exponent enumeration and the shorter column check exclude the two classes through $10^{1000}$. This is an independent bounded replay, within the larger reported range of [Chhoda's manuscript](https://aixiv.online/abs/2610.01301).

The [source comparison](canonical-blocks.md) identifies (3)'s numerator as the polynomial in Chhoda's invariant. His archive obtains stronger bare cofactor constants and uses the same inverse construction in an earlier census. The relaxed profile $u$ of order $n^{1/10}$, $v$ of order $n^{3/10}$ still satisfies (3), (2) and the first product inequality, even if $E=v$. Enforcing the row equation and the square condition uniformly in this region remains open. The [comparison at six](six-seven-bridge.md) uses a related product and an all-degree obstruction.
