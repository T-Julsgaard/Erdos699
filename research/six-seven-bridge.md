# What the seventh numerator row supplies

Consider the index-six position pattern $(r_2,r_3,r_5)=(2,1,0)$, and a column $6<j\le n/2$. Put $k=n-j,\ h=n-5$, and write

$$
n-2=P_2u_2,\qquad n-1=P_3u_3,\qquad n=P_5u_5,
$$

where $P_p$ is the full power of $p$ on the indicated row. The hard size profile in the [index-six degree obstruction](https://github.com/plasma-ai/erdos/blob/6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d/wiki/research/erdos_699/remaining/details/index_6_curve_obstruction.md) has exponents $(e_2,e_3,e_5)=(.31,.36,.31)$, with $e_p=\log_h u_p$. It is a point in a relaxation. No row or column realizing its exact sizes is assumed.

## Exact comparison with one seven witness

In the pinned [index-seven certificate](https://github.com/plasma-ai/erdos/blob/6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d/wiki/research/erdos_699/proofs/details/index_7_complete.md), take the root with positions $(2,1,0)$ and baseline vector $(2676,2921,2679)/10000$. Its leaf uses one polynomial inequality and the three relaxed lower bounds $(2675,2920,2678)/10000$. The polynomial `poly_coprime_last` has degree $786$ and row multiplicities

$$
(282,237,198,196,157,131,109).
$$

With the certificate's finite-height coefficient allowance, the inequality at seven is

$$
198e_2+237e_3+282e_5\le 193+\frac{323861}{10^8}.
$$

The relaxed lower bounds give $197.6886$ for the left side. Combining the four inequalities with weights $(1,198,237,282)/718$ cancels the three variables and gives the negative right side $-468536139/71800000000$. These are the exact weights and margin of the pinned leaf. At the hard size profile the left side is $234.12$, a limiting excess of $41.12$ over $193$. Removing row six, which corresponds to $n-6$, changes $193$ to $302$ because its contribution is $109$. The same profile then has a deficit of $67.88$ before the coefficient allowance. The row indices here start at zero.

The hard profile satisfies all five relaxed initial pair alternatives and all 192 retained joint clauses applicable to these positions. Its smallest slack among the relaxed clauses is $1362467/10^8$, on `source_028`. This pointwise check uses the rational clause data, without regenerating the Padé estimates, interpolation ranks or finite certificate at seven. The polynomial inequality from the extra row is the clause that cuts this point out in the selected leaf. [Rational forest and source data](https://github.com/plasma-ai/erdos/tree/6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d/wiki/research/erdos_699/computations)

## A bound on the actual column at six

Assume $P_2\ge8,\ P_3\ge9,\ P_5\ge25$, and let $Q_t$ denote the part of $n-t$ supported on primes at least seven. These hypotheses hold in the cited hard six regime. Direct valuation gives

$$
(Q_0,Q_1,Q_2,Q_3,Q_4,Q_5,Q_6)
=\left(\frac{u_5}{2},u_3,u_2,n-3,\frac{n-4}{6},\frac{h}{5},\frac{h-1}{4}\right).
\tag{1}
$$

A bad sextic column must have low label $j\bmod R\le t$ at each full component $R\mid Q_t$ for $0\le t\le5$. On row six define $T$ to be the product of those full components $R\mid Q_6$ at which $j\bmod R\le6$. Within $T$, let $T_0$ collect labels $0,6$ and $T_1$ collect labels $1,5$. Let $R_5$ collect the components of $Q_5$ with labels $0,5$. Only the low labels enter these definitions. For the smooth primes define

$$
L_5=\gcd(P_5,j),\quad
L_3=\max_{r=0,1}\gcd(P_3,j-r),\quad
L_2=\max_{r=0,1,2}\gcd(P_2,j-r).
$$

Use the degree-20 polynomial

$$
F(X,Y)=(XY)^4((X-1)(Y-1))^3((X-2)(Y-2))^2(X-3)(Y-3),
$$

the explicit product recorded at seven as `poly_005`. Its minimum orders on rows zero through six are $(8,7,6,5,4,3,2)$. The endpoints in row five get one extra order. The endpoint and next-to-endpoint groups in row six get two and one extra orders respectively. Each $L_p$ can be included at a label attaining the maximum since $L_p\mid j-r$ and $L_p\mid k-(t-r)$ at the appropriate $t$. The three $L_p$ are pairwise coprime and coprime to all rough components. All $Q_t$ are pairwise coprime. Consequently

$$
(Q_0L_5)^8(Q_1L_3)^7(Q_2L_2)^6 Q_3^5Q_4^4Q_5^3
T^2 T_0^2 T_1 R_5\mid F(j,k).
$$

For $j>6$ the value is positive and $F(j,k)\le (jk)^{10}\le n^{20}/4^{10}\le h^{20}$. The last inequality uses $n\le2h$. By (1),

$$
\boxed{(u_5 L_5)^8 (u_3 L_3)^7 (u_2 L_2)^6 T^2 T_0^2 T_1 R_5
\le C h^8,\qquad C=2^8 6^4 5^3=41472000.}
\tag{2}
$$

With $u_2,u_5\ge h^{31/100}$ and $u_3\ge h^{9/25}$, this gives $L_5^8L_3^7L_2^6T^2 T_0^2 T_1 R_5\le C h^{57/50}$. At the source's comparison height $h\ge10^{425}$, we have $C<h^{1/50}$, hence

$$
T<h^{29/50},\qquad \frac{Q_6}{T}>\tfrac18 h^{21/50}>h^{41/100}.
\tag{3}
$$

The quotient in (3) consists of full prime-power components that fail the low label on $n-6$ for this same column. A component at $7$ of exponent one is inactive in $\binom n7$, so at most a factor $7$ need be discarded if interpreting these as witnesses at seven. The bound also excludes an index-six column whenever its passing row-six components have too much mass, even if some of them fail higher Lucas digits.

Dropping other positive factors in (2) also yields

$$
\begin{aligned}
u_5L_5&\le C^{1/8} h^{181/400},\\
u_3L_3&\le C^{1/7} h^{183/350},\\
u_2L_2&\le C^{1/6} h^{1/2}.
\end{aligned}
\tag{4}
$$

At each selected prime $p$, all levels $L_p<p^f\le P_p$ in Kummer's formula contribute a carry. The row residue is $t$ at those levels, where $t$ is the selected row. For $p=2,t=2$, $L_2\ge2$ ensures $p^f>t$. At the other two primes $p^f>t$ is automatic. A column residue at most $t$ would give a label with gcd at least $p^f$, contrary to the definition of $L_p$. Therefore the actual overlap $p^{\min(v_p(n-t),v_p\binom nj)}$ is at least $P_p/L_p$. Since $n-t\ge h$, (4) gives lower bounds $C^{-1/8}h^{219/400}$, $C^{-1/7}h^{167/350}$, $C^{-1/6}h^{1/2}$ in prime order $5,3,2$. In particular the $u_5$ cap improves the previous bound $u_5<\sqrt h$ in the stated box. This calculation supplements the [degree-12 carry restriction](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_6_carry_constraints.md).

## Limits of this transfer

The six point profile in the published covering can be moved into the interior with respect to every non-row line. Keep rows zero through three as in that source and replace rows four and five, in units of $1/16000$, by

$$
(3394,2273,4666,2273,3394),\qquad (1,3753,4246,4246,3753,1).
$$

Increase each of the covering coefficients for $X=2$ and $Y=2$ from $1851$ to $1871$, in the same units. The sum of covering coefficients is $15894/16000$. The three pairs of coordinate lines have incidences $15991/16000,\ 15989/16000,\ 14398/16000$. The three row lines have incidence one. Every point weight is positive, and each is at most the sum of its covering coefficients. Bézout's theorem therefore bounds every irreducible curve other than the covering lines by $15894/16000$ times its degree, while the covering lines satisfy their separate bounds. Thus even a per-label size analysis can place positive mass on every group and retain strict slack on every non-row line. The adjacent-row determinant gives size inequalities on such lines. Its exponent form alone cannot refute this relaxed profile.

There is a separate boundary test when row six is allowed total exponent $57/100$. Use these weights in units of $1/200$.

| Row | Weights by increasing $X$ |
| ---: | --- |
| 0 | 62 |
| 1 | 36, 36 |
| 2 | 31, 0, 31 |
| 3 | 65, 35, 35, 65 |
| 4 | 6, 61, 66, 61, 6 |
| 5 | 0, 68, 32, 32, 68, 0 |
| 6 | 0, 0, 36, 42, 36, 0, 0 |

Every line has incidence at most one, and every irreducible conic has incidence at most two. The checker verifies lines by pairs of positive-weight points. An irreducible conic is smooth. With at most four positive-weight points its incidence is bounded by $4\cdot68/200<2$. Otherwise five positive-weight points, no three collinear, determine it. The checker enumerates all $9378$ such five-tuples, uses integer minors, and finds maximum incidence exactly two. This proves that products of lines and conics cannot improve the limiting uniform $T$ exponent $57/100$ at the hard profile using only the seven row totals. Higher-degree factors and extra arithmetic conditions lie outside this boundary test.

## The inverse configurations as S-unit equations

*Status: a standard reduction and a dimension count. Queue item B4, first session, 5 December 2026. The branch is open.* Under the hypotheses of (1), $n-2$ carries the full power $P_2\ge8$, so $n\equiv2\pmod8$ and $Q_0=u_5/2$ is odd. Write $P_2=2^a$, $P_3=3^b$ and $P_5=5^c$. The three rows are $n=2\cdot5^cQ_0$, $n-1=3^bu_3$ and $n-2=2^au_2$. Eliminating $n$ gives

$$
5^cQ_0-2^{a-1}u_2=1,\qquad 2\cdot5^cQ_0-3^bu_3=1.
\tag{5}
$$

1. *Fixed cofactors.* For a fixed triple $(Q_0,u_2,u_3)$, (5) is a pair of $S$-unit equations with $S=\{2,3,5\}$. Baker's method bounds $a,b,c$ effectively, so rows with bounded cofactors are effectively finite. This is the analogue at six of Proposition 6 at three.
2. *Growing cofactors.* The first equation of (5) gives $\Lambda=c\log5-(a-1)\log2+\log(Q_0/u_2)$ with $0<\Lambda<2/(n-2)$. Matveev's bound for three logarithms over $\mathbb Q$ gives $\log\Lambda>-K(1+\log B)\log\max(Q_0,u_2)$, where $B=\max(a,c)$ and $K=1.4\cdot30^6\cdot3^{4.5}\log2\log5<1.6\cdot10^{11}$. So a row is effectively excluded once $\max(Q_0,u_2)<n^{1/(K(1+\log\log_2n))}$, up to a constant. In the hard box $\max(Q_0,u_2)$ is about $h^{.31}$. The bound then fails by the factor $.31K(1+\log\log_2 n)$. The $3$-adic form from the second equation has the same defect. This is the obstruction already recorded at index five: the third logarithm has height proportional to $\log h$.
3. *Dimension.* Since $Q_0<P_2/2$ in the hard box, the exponent pair $(a,c)$ determines $Q_0$ as the least inverse of $5^c$ modulo $2^{a-1}$, and hence the row. The configurations therefore form a two-parameter family indexed by $(a,c)$, with one further exponential condition $3^b\mid n-1$. Bounds (2)–(4) restrict the column through overlaps and passing mass. They are inequalities, so they impose no equation on $(a,c)$ and force no one-parameter subfamily.

A heuristic count supports finiteness but proves nothing. At height near $h$ there are $O((\log h)^2)$ pairs. The inverse lies below $h^{2/5}$ with probability about $h^{2/5}/2^{a-1}$, which is at most about $h^{-1/5}$ in the box and about $h^{-.29}$ at the hard profile, and $3^b\ge h^{3/5}$ divides $n-1$ with probability about $h^{-3/5}$. The sum over dyadic heights converges.

So the first route to B4, the rows alone, meets the index-five obstruction. The remaining route is a column restriction beyond the size model. In the pattern $(2,1,0)$, rows zero through two carry the cubic column model of index three: $Q_0\mid j,k$, $u_3\mid H,H_1$, and the row-two groups split as $C_0,B,C_2$, with $H-H_1=3^bu_3$. In the cubic case the corresponding difference is $\lambda Q_1$ with $\lambda\le3$. Here it carries the growing power $3^b$.

**Session two: the cubic column identities.** *Status: algebraic identities and a size count. B4 is parked under its stop rule.* Put $A=C_0C_2$ and $G=Q_0^2A$. The labels give $G\mid H$ and $u_3B^2\mid H_1$. Here $Q_0^2\mid H$ because $Q_0\mid j,k$, and $u_3$ divides both $H$ and $H_1$. Write $H=u_3Gr$ and $H_1=u_3B^2e$. Then

$$
Gr-B^2e=3^b,\qquad n-2=2^aAB,\qquad n=2\cdot5^cQ_0,\qquad D^2=n^2-4u_3Gr.
\tag{6}
$$

At index three the right side of the first equation is $\lambda\le3$, and bounded $(e,r)$ gave the genus-one quartics of Proposition 6. Here the size model makes both parameters large. The product behind (2) gives $(jk)^{10}\ge F(j,k)\ge c\,h^{12}(u_5^8u_3^7u_2^6)$, so at the hard profile $H=jk\ge c\,h^{1.886}$ and $j\ge c\,h^{.886}$. Hence $r\ge c\,h^{.596}$ and $e\ge c\,h^{.906}$, using $A,B\le u_2$. No parameter of (6) is bounded. Every sector of bounded quotients is empty at large heights, and (6) keeps three independent $S$-units. So neither route of B4 gives a curve or a Thue–Mahler equation.

## Replay and exact row enumeration

Run `node verification/check-six-seven-bridge.mjs` for the multiplicities, constants and point weights. To replay the rational leaf and source margins, give the checker the directory containing the pinned files `erdos_699_index_7_effective.json`, `erdos_699_index_7_relaxed_sources.json`, and `erdos_699_index_7_polynomial_bounds.json`. Retrieve the first two through Git LFS at revision `6ca84eeb1eb98dcb7012e2a628982cfc0b3b809d`. The third is a regular file. The checker verifies their SHA-256 digests. This verifies one rational leaf and its pointwise source comparison. The full seven replay is still outstanding.

For a bounded actual-row test, use $n=2P_5Q_0$ and $n-2\equiv0\bmod P_2$. Then $P_5Q_0\equiv1\bmod P_2/2$. In the hard box $u_2\le h^{2/5}$, (4) implies $Q_0<P_2/2$ for $h\ge10^7$, since $C^{50}<10^{413}$ gives $C^{1/8}h^{181/400}<h^{3/5}\le P_2$. Thus each pair of exponents for $P_2,P_5$ has at most one candidate $Q_0$, its least positive inverse. The [row checker](../verification/check-six-power-pairs.mjs) enumerates $P_2\le h_{\max}+3,\ P_5\le(h_{\max}+5)/2$, constructs $n$, and tests the height and both exact valuations. It computes $P_3$ for rows divisible by the least power of $3$ at least $h_{\min}^{3/5}$, which must divide $n-1$ if $u_3\le h^{2/5}$. The final box and the joint cap in (2) with the column factors dropped are tested by raising integers to powers.

| Height interval | Exponent pairs | Exact $2,5$ candidates | Pass necessary minimum $3$-power | Pass $u_3\le h^{2/5}$ |
| --- | ---: | ---: | ---: | ---: |
| $10^7\le h\le10^{1000}$ | 4,742,851 | 948,963 | 56 | 0 |
| $10^{425}\le h\le10^{1000}$ | 4,742,851 | 778,030 | 0 | 0 |

Replay using `node verification/check-six-power-pairs.mjs 1000 7` and `node verification/check-six-power-pairs.mjs 1000 425`. The checker also compares its inverse generation with direct row enumeration through $h=100{,}000$ on the domain $P_2\ge8,\ P_3\ge9,\ P_5\ge25,\ Q_0<P_2/2$. The overall interval has a control at $(v_2(n-2),v_3(n-1),v_5(n))=(17,9,61)$, where the minimum $3$-power holds but $u_3$ is too large. No column factorization was reached. This is a bounded replay within Chhoda's reported exclusion at six for $n<2^{23881424}$. [Chhoda's manuscript, Theorem 1.2](https://zenodo.org/records/23217290)

The relaxed hard profile continues to satisfy all the size inequalities identified here. The concrete gap is an effective exclusion of the growing simultaneous inverse configurations or a column restriction beyond the size model. The next queue item is the transfer of the quartic three-factor model to the quintic class $9\bmod72$.
