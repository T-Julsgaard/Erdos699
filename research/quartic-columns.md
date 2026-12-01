# The common column in the two quartic classes

Let $n\equiv48$ or $27\pmod{72}$, and let $4<j\le n/2$. Put $k=n-j$ and let $Q_t$ be the part of $n-t$ supported on primes at least five. Write $c_1=(n-1)/Q_1$ and $c_2=(n-2)/Q_2$. These are $(1,2)$ in the $48$ class and $(2,1)$ in the $27$ class. The four $Q_t$ are pairwise coprime, and each of their prime-power components is active in $\binom n4$. The low-label condition at $p^e\Vert Q_t$ is $j\bmod p^e\le t$.

## Exact reduction for the low labels

Put $H=jk$ and $H_1=(j-1)(k-1)=H-(n-1)$. Let $M$ collect the prime-power components of $Q_2$ at label $1$, and let $E$ collect the components of $Q_3$ at the endpoint labels $0,3$. Thus $B=Q_2/M$ and $I=Q_3/E$ collect the complementary labels. Each of these splits separates full prime-power components.

The same column gives the two divisibilities

$$
Q_0^2 Q_1 B E\mid H,\qquad Q_1 M^2 I\mid H_1.
\tag{1}
$$

In row zero, both $j$ and $k$ are multiples of $Q_0$. In row one, one of $j,k$ and one of $j-1,k-1$ are multiples of a given component, since the low labels of $j,k$ are complementary. In row two, an endpoint puts its component in $H$, whereas label $1$ puts it in both $j-1$ and $k-1$. In row three, endpoints put their components in $H$, and each interior label puts its component in one factor of $H_1$. The prime powers from distinct rows are coprime.

For $A=H/Q_1$ and $D=n-2j$, the equivalent system is

$$
Q_0^2 B E\mid A,\qquad
M^2 I\mid A-c_1,\qquad
D^2=n^2-4Q_1 A.
\tag{2}
$$

In a search over $A,D$, require $D\equiv n\bmod 2$ and $0\le D\le n-10$, and take $j=(n-D)/2$. To see sufficiency, use the following elementary fact. If $p^e\mid x+y$ and $p^{2e}\mid xy$, then $p^e\mid x,y$. Indeed, if $v_p(x)<e$, then $v_p(y)=v_p(x)$, contradicting the product bound. Apply the fact to $(j,k)$ in row zero and $(j-1,k-1)$ for $M$. For $Q_1,B,E,I$ the corresponding two factors in (1) sum to $n$ or $n-2$. That sum is $1,2,3,1$, respectively, modulo the relevant full prime power. At most one factor can be divisible by the prime, so the full component selects exactly one of the designated labels. Thus (2), with unitary splits, is equivalent to all four low-label tests on the same admissible column. The splits can be recovered as $M=\gcd(Q_2,A-c_1)$ and $E=\gcd(Q_3,A)$. Using those gcds in (2) also forces them to be unitary, since $p\ge5$ cannot divide both $A$ and $A-c_1$.

The weaker condition $Q_2\mid A(A-c_1)$ follows immediately. It loses the square modulus on the middle group. At the single row-two component $25$ for $(n,j)=(27,6)$, $H\equiv1\bmod25$, but $H_1=100$ is not divisible by $25^2$. This pair also fails other low-label tests.

## A cofactor exclusion at every height

Multiplying the first divisibility of (1) twice and the second once gives the positive integer divisor

$$
Q_0^4 Q_1^3 Q_2^2 Q_3 E \mid H^2H_1.
$$

The bounds $H\le n^2/4$ and $H_1\le(n-2)^2/4$ now give

$$
Q_0^4 Q_3 E
\le \frac{c_1^3 c_2^2 n^4}{64(n-1)^3}
<\begin{cases}
n/15 & n\equiv48\pmod{72},\\
n/7 & n\equiv27\pmod{72}.
\end{cases}
\tag{3}
$$

The strict comparisons follow from $15\cdot48^3<16\cdot47^3$ and $7\cdot27^3<8\cdot26^3$, since $n/(n-1)$ is decreasing. Every row violating (3) with $E=1$ is good at index four. For instance, the entire size range $Q_0\ge n^{1/5}$, $Q_3\ge n^{3/10}$ is excluded in both classes. This range's lower corner independently satisfies the previously recorded product bound at the level of exponent profiles. That comparison makes no assertion about solutions of the row equation or about the scope of Chhoda's invariant. If the endpoint group comprises all of $Q_3$, the stronger exclusion uses $Q_0^4Q_3^2$ in (3).

The growing cofactors from the row equation are $u=Q_0,v=Q_3$. Write $a=v_2(n)$ and $b=v_3(n-3)-1$ in the $48$ class, and $a=v_2(n-3)$ and $b=v_3(n)-1$ in the $27$ class. Then $a\ge3,b\ge1$ and

$$
\begin{array}{c|c|c}
n\bmod72 & n/3 & \text{row equation}\\ \hline
48 & 2^a u & 2^a u-3^b v=1\\
27 & 3^b u & 3^b u-2^a v=1.
\end{array}
$$

If $P'$ is the displayed smooth power multiplying $v$, then $v=(n-3)/(3P')$, so (3) gives $u^4E<P'$ in both cases. In particular, for each fixed exponent pair, the congruence $Pu\equiv1\bmod P'$ allows at most one positive $u$ under this bound. This observation gives a finite enumeration in the exponent plane whenever a height ceiling is specified.

## Adjacent rows and quotient digits

For label groups $R\mid n-t,\ S\mid n-s$ with labels $r,l$, their exact determinant is

$$
RS\,(JN'-J'N)=(t-s)j+(l-r)n+rs-lt,
$$

where $J=(j-r)/R,\ J'=(j-l)/S,\ N=(n-t)/R,\ N'=(n-s)/S$. For adjacent rows this is the CRT congruence for the two groups, because $t-s=\pm1$. For $t=1,s=2$ the right-hand side is nonzero for $4<j\le n/2$ and its absolute value is at most $2n-7$. The exact label-dependent bounds are often smaller. In particular, if $R_0,R_1$ are the row-one groups, then $R_0 M\mid k-1$ and $R_1 M\mid j-1$. Their product is the factor $Q_1M^2$ of (1). The previously recorded last-two-row criterion uses the same CRT identity with $t=2,s=3$. It applies to individual prime powers, and the identity also applies to their products within a label. [Prior adjacent-row and fixed-slope arguments](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/indices_4_5_row_zero.md)

In both classes row one must use both labels. In the $48$ class a single label modulo $n-1$ leaves only $j=0,1$ in the column interval. In the $27$ class the only additional possibility is $j=(n-1)/2$, for which $2j\equiv1\pmod{Q_2}$. At any component of $Q_2$, the possible values of $2(j\bmod p^e)-1$ under a low label are $-1,1,3$, none divisible by $p\ge5$.

Row two must use the middle group and at least one endpoint. If $M=1$, (1) requires $Q_1Q_2\mid H$, but $(n-1)(n-2)/2>n^2/4$ for $n\ge27$. If $M=Q_2$, then $Q_2\mid j-1$. This is impossible in the $27$ class and leaves only $j=n/2$ in the $48$ class. That column fails row one since $2j\equiv1\pmod{Q_1}$. Thus each of rows one and two has at least two active primes. Its smallest full prime power $p^e$ is at most $\sqrt{n-t}$, and hence $(n-t)/p^e\ge p$. There is a quotient with more than one base-$p$ digit in each row. This does not imply a failed higher digit.

Given a column from (2), the full criterion still checks every active prime. With $r=j\bmod p^e$, require the base-$p$ digits of $(j-r)/p^e$ to be dominated by those of $(n-t)/p^e$. If $j/n=x/q$ is reduced, then $q\mid n/Q_0$, so the prior fixed-slope divisibility $Q_t\mid\prod_{r=0}^t(tx-rq)$ is equivalent to the low conditions at $t\ge1$, since $p\nmid q$ and two distinct factors cannot both be divisible by $p$. Equation (2) records the same low-label information and yields the explicit uniform product bound (3). It does not impose the quotient inequalities. The relation to the separate quartic invariant in Chhoda's §8 remains to be checked against the manuscript. [Quotient digit formulation at five](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/index_5_higher_digits.md) · [Chhoda release](https://zenodo.org/records/23217290)

## Exact bounded calculation

From the repository root run `node verification/check-quartic-columns.mjs 100000000`. The [checker](../verification/check-quartic-columns.mjs) compares the square-split test and direct low labels on all 694,583 admissible pairs through $n=10{,}000$ in the two classes. It also compares the row-one CRT enumeration with direct enumeration there. For each row through $10^8$, it strips $2,3$ and tests the rational inequality in (3) with $E=1$. It enumerates every row-one CRT class on the remaining rows and then applies the other row conditions to the same column.

| Class | Rows | Pass row bound | Row-one columns | Also row zero | Also quotient digits at rows zero and one | Also row two's low labels, with or without quotient digits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $48\bmod72$ | 1,388,889 | 4 | 2 | 2 | 0 | 0 |
| $27\bmod72$ | 1,388,889 | 7 | 17 | 17 | 8 | 0 |

For example, $(n,j)=(12288,2234)$ passes the row bound and the low labels in rows zero and one, but fails a quotient digit there. At $(27,13)$ the full conditions in those two rows hold while row two fails. These are bounded controls with partial row conditions. There were no columns passing all four low-label tests in this domain.

The bound does not give a last row. For instance, the relaxed size profile $u$ of order $n^{1/10}$, $v$ of order $n^{3/10}$ has a power of $n$ to spare in (3) even with $E=v$. The profile makes no claim to a row or column satisfying the exact equations. The next discriminating test is to enumerate the unique modular inverse candidate for each exponent pair in a stated domain, and check whether any row surviving (3) also lies in the growth range where the small-cofactor results lose power.
