# Common-column restrictions in the two quintic classes

Take $i=5$, $5<j\le n/2$, and $k=n-j$. The maximal powers of two and three occur on $n,n-1$ in the two remaining classes. In class $9\bmod72$, write $n=3^b v,\ n-1=2^a u$, with the reported growing-cofactor profile $(\log_n v,\log_n u)\to(.10,.40)$. In class $64\bmod72$, write $n=2^a u,\ n-1=3^b v$, and use the hard profile $(\log_n u,\log_n v)\to(.13,.34)$ from the quintic degree obstruction. Both profiles below are limiting size assignments, and no sequence of bad columns is assumed to exist. [Chhoda §8 and Appendix B](https://zenodo.org/records/23217290) · [Quintic cofactor and degree obstruction](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/five_curve_obstruction.md)

## Exact symmetric low-label system

Let $R_t$ be the product of the full prime powers $p^e\Vert n-t$ that are active in $\binom n5$. For $p\ge7$, every such component is active. For $p=5$, retain the full $5^e$ if $e\ge2$ and omit the component if $e=1$. This is the prime endpoint in the [canonical-block formula](canonical-blocks.md#what-the-canonical-divisor-records). In each class $R_0,R_1$ equal their indicated growing cofactors up to removal of an inactive factor five. For $t=2,3,4$, $R_t=(n-t)/(d_t\epsilon_t)$, where $\epsilon_t=5$ for an inactive five and one otherwise. The smooth parts $(d_2,d_3,d_4)$ are $(1,6,1)$ at $9\bmod72$ and $(2,1,12)$ at $64\bmod72$. In particular $R_t\ge n/120$ there.

Put $H_s=(j-s)(k-s)=H_0-s(n-s)$ and $D=k-j$. On row $t$, a full active component with low label $r$ on $j$ has label $t-r$ on $k$. Group by $\min(r,t-r)$. Let $B,M$ be the endpoint and middle groups on row two, $E,I_3$ the endpoint and interior groups on row three, and $U_0,U_1,U_2$ the three groups on row four, in this order. The splits are unitary and exhaust their respective rows.

| Row | Equivalent low conditions |
| ---: | --- |
| 0 | $R_0^2\mid H_0$ |
| 1 | $R_1\mid H_0$ |
| 2 | $B\mid H_0,\ M^2\mid H_1$ |
| 3 | $E\mid H_0,\ I_3\mid H_1$ |
| 4 | $U_0\mid H_0,\ U_1\mid H_1,\ U_2^2\mid H_2$ |

For a group at a repeated root on an even row, the full square modulus is needed. If $p^e$ divides the sum of the two shifted coordinates and $p^{2e}$ divides their product, then both coordinates are divisible by $p^e$. At each other group the shifted sum is a nonzero residue modulo $p$, so at most one shifted coordinate is divisible by $p$; the whole component must divide that coordinate. This proves necessity and sufficiency, as at four. The switch to the normalized variable $A=H_0/R_1$ gives the square condition $D^2=n^2-4R_1A$, with $D\equiv n\bmod2$ and $0\le D\le n-12$. The quartic conic $(n-1)(n-2)-H_0$ still has the divisor $R_1 B I_3$. Those three factors respectively use $n-1$, $n-2$, or $H_1\equiv0,\ n\equiv3$ at the relevant prime power.

In the odd class $D>0$. In the even class a hypothetical low-label column with $D=0$ would satisfy $2r\equiv3\bmod p^e$ at an active row-three component with $0\le r\le3$. That congruence is impossible for $p\ge5$; row three has an active prime because $n-3$ is coprime to six and exceeds five.

## Bounds on the groups and the position of the column

In polynomials below write $s=X+Y,\ H=XY,\ H_a=(X-a)(Y-a),\ D=Y-X$. Use

$$
S=s^2+2H-9s+14,\qquad T=3s^2-2H-15s+18,\qquad
L=X+2Y-4,\quad R=2X+Y-4 .
$$

All the factors below are positive at $X=j,\ Y=k$. For $S,T$, use $0<H\le n^2/4$ and $n\ge12$; the other factors are positive by the column bounds and $D>0$. A product of degree $d$ with minimum order $m_t$ on row $t$, and at least $\eta$ additional orders on a label group $G_*$, gives

$$
\left(\prod_t R_t^{m_t}\right)G_*^\eta \mid F(j,k),\qquad
F(j,k)\le C_F n^d .
\tag{1}
$$

The same statement holds if the additional orders cover the complementary groups instead. The extra orders are at specified grid points, so they apply to the prime powers selected by the actual column.

| Product | $d$ | $m_0,\ldots,m_4$ | Additional divisor in (1) |
| --- | ---: | --- | --- |
| $H D H_1$ | 5 | $3,2,1,1,1$ | $M^2$ |
| $H^4H_2^2S^3T$ | 20 | $8,4,0,5,4$ | $B^{10}$ |
| $H^3D H_1$ | 9 | $7,4,3,1,1$ | $E^2$ |
| $L^6R^6 H_2^3 H_1^5 S$ | 30 | $0,5,10,0,6$ | $I_3^{15}$ |
| $H^3H_1^2H_2$ | 12 | $6,5,4,3,2$ | $U_0$ |
| $H_1^2 S T^3$ | 12 | $0,2,4,3,0$ | $U_1^6$ |
| $H^5D H_2^2H_1^3$ | 21 | $11,8,7,5,3$ | $(U_0U_2)^2$ |
| $H D^2H_2$ | 6 | $4,1,2,1,0$ | $U_2^4$ |
| $H^3H_1^2S$ | 12 | $6,5,4,3,0$ | $(U_0U_1)^3$ |
| $H^3D^3H_1S^2$ | 15 | $9,4,5,3,3$ | — |

For a hypothetical sequence approaching the specified profile, (1) bounds the exponents $\log_n G_*$ by the following intervals up to terms tending to zero. The lower bounds follow by complementing in a row of exponent one.

| Group | Profile $(.10,.40)$ | Profile $(.13,.34)$ |
| --- | --- | --- |
| $M$, row two middle | $[.14,.45]$ | $[.14,.465]$ |
| $I_3$, row three interior | $[.15,.80]$ | $[.135,.82]$ |
| $U_0$, row four endpoints | $[0,.40]$ | $[0,.52]$ |
| $U_1$, row four adjacent | $[.15,.70]$ | $[.075,.72]$ |
| $U_2$, row four middle | $[.20,.55]$ | $[.16,.535]$ |

For example, the degree-20 product gives a bound of $.86$ on the row-two endpoint exponent in either profile, so the middle group has exponent at least $.14$. The degree-12 product $H^3H_1^2S$ bounds the complement of the row-four middle group, and hence requires that group to grow. Thus the labels on the same column constrain which groups are large, even though no uniform contradiction follows.

One can keep the actual sizes in two of the upper estimates. For $H^3H_1^2H_2$, use $H_a\le jn$, giving

$$
\liminf\log_n j\ \ge\ 14/15\quad\text{or}\quad 137/150,
$$

respectively. For $H^3D^3H_1S^2$ use the bound $C_F n^{12}D^3$, giving $\liminf\log_n D\ge .50$ or $.51$, respectively.

## An exclusion using the higher quotient digits

On the three even rows $t=0,2,4$, use only the middle group, respectively $R_0,M,U_2$. For each full component $p^e$, put $N=(n-t)/p^e$ and $f_p=v_p(N-1)$, and let $W_t$ be the product of $p^{f_p}$ in that group. For a bad column $N>1$, since after the low block the two positive shifted coordinates sum to $N$. The [quartic quotient argument](canonical-blocks.md#keeping-extra-rough-factors-from-the-actual-column) applies at $p=5$ as well, including when its active exponent is two or higher. At the middle label, the first $f_p$ quotient digits of $N$ encode one. The two shifted column quotients sum to $N$, so one is divisible by $p^{f_p}$. Thus the corresponding $H_{t/2}$ has valuation at least $2e+f_p$.

For $F=H^3H_1^2H_2$ this yields the exact divisor

$$
R_0^6R_1^5R_2^4R_3^3R_4^2\,U_0W_0^3W_2^2W_4\mid F(j,k).
\tag{2}
$$

At the class-nine limiting profile the exponent budget for $U_0W_0^3W_2^2W_4$ is $.40$. If the quotient of every component of $M,U_2$ satisfies $N\equiv1\bmod p^e$, then $W_2\ge M,W_4\ge U_2$, requiring exponent at least $2\cdot.14+.20=.48$ already. This specifies a family excluded by higher digits, beyond the low-label bounds alone.

An explicit tail follows with wide constants. For $n\ge12$, $S\le2n^2,\ T\le3n^2,\ H_a\le n^2$, and $R_2,R_3,R_4\ge n/120$. The second, ninth and fifth products of the table, with this supplement to the fifth, give respectively

$$
M^{10}\ge\frac{R_0^8R_1^4}{24\cdot120^{19}n},\qquad
U_2^3\ge\frac{R_0^6R_1^5}{2\cdot120^{10}n^2},\qquad
W_0^3W_2^2W_4\le\frac{120^9 n^3}{R_0^6R_1^5}.
$$

Raise the inequality on $W_2^2W_4$ to the fifteenth power and use $W_2^{30}W_4^{15}\ge M^{30}U_2^{15}$. This yields

$$
R_0^{144}R_1^{112}\le A n^{58},\qquad A=24^3\cdot2^5\cdot120^{242}.
$$

In particular $R_0\ge n^{.099}$ and $R_1\ge n^{.399}$ exclude the specified quotient family for $n\ge10^{550}$, since $A^{125}<10^{550\cdot118}$. In the class-sixty-four profile, also impose $W_0\ge R_0$, for example the same quotient condition at all row-zero components. Then the left side gains a factor $R_0^{45}$. With $R_0\ge n^{.129},R_1\ge n^{.339}$, this excludes that family for $n\ge10^{120}$, since $A^{1000}<10^{120\cdot4349}$. These tails overlap the much larger bounded exclusion reported by Chhoda. The quotient hypotheses have no demonstrated uniform analogue covering all components. [Chhoda's bounded-height theorem](https://zenodo.org/records/23217290)

## A residual obstruction for pure degree bounds

The class-nine profile also has an all-degree point covering, independent of the earlier class-sixty-four covering. In units of $1/1000$, give the rows these point weights in increasing order of $X$.

| Row | Weights |
| ---: | --- |
| 0 | $110$ |
| 1 | $205,205$ |
| 2 | $361,278,361$ |
| 3 | $229,271,271,229$ |
| 4 | $85,236,358,236,85$ |

Give each of the lines $X=a,Y=a$ for $a=0,1,2$ coefficients $131,74,98$, respectively. Give row lines $X+Y=2,3,4$ coefficients $132,99,162$. All coefficients have the same unit $1/1000$. Each point weight is at most the sum of its covering coefficients. The coefficient total is $999/1000$, the coordinate lines' weighted incidences are at most $.99$, and the row lines' incidences are one. As in the [six point covering](six-seven-bridge.md#limits-of-this-transfer), Bézout and factorization show

$$
\sum_{X+Y\le4} w_{X,Y}\operatorname{ord}_{(X,Y)}F\le\deg F
$$

for every nonzero polynomial. The row capacities are $(.11,.41,1,1,1)$, strictly dominating both small-row exponents at class nine. Subtracting $.01$ at row zero and $.005$ at each row-one point gives positive weights at the target, with strict slack on non-row curves. The original weights have squared norm $939846/10^6<1$, so they also obstruct obtaining a unit gain using a residual quadratic cost below one, by the same Cauchy argument as the published obstruction. The equality and margin tests here concern exponent sizes. Actual possible prime powers and higher digits are separate arithmetic inputs.

## Column orders and contact along the smooth rows

*Queue item B6, 5 December 2026. Status: algebraic proof for Proposition 5, exact Bézout certificates for the barrier, bounded search for the gap between them.* At index four the tangent polynomials gained by contact with a row carrying a large smooth power. Here the smooth powers sit on rows zero and one. In class $64\bmod72$ they are $2^a\Vert n$ and $3^b\Vert n-1$. In class $9\bmod72$ they are $3^b\Vert n$ and $2^a\Vert n-1$. Write $\mu,\nu$ for the exponents of the row-zero and row-one cofactors $R_0,R_1$. The profiles are $(\mu,\nu)=(.13,.34)$ and $(.10,.40)$, respectively. The column order is $\rho=\log_n$ of the smooth power dividing $j$ at the origin, or $j-r$ at a row-one label $r$.

**Proposition 5.** In the notation of the product table, with $U_0$ the row-four endpoint group,

$$
\begin{aligned}
&\text{class }64:&\ 2^{6v_2(j)}R_0^6R_1^5U_0&<C n^3, &\ 3^{5v_3(j-r)}R_0^6R_1^5U_0&<Cn^3\quad(r\in\{0,1\}),\\
&\text{class }9:&\ 3^{6v_3(j)}R_0^6R_1^5U_0&<C n^3, &\ 2^{5v_2(j-r)}R_0^6R_1^5U_0&<Cn^3\quad(r\in\{0,1\}),
\end{aligned}
$$

with $C=120^9/4096$. *Proof.* The product $H^3H_1^2H_2$ is divisible by $R_0^6R_1^5R_2^4R_3^3R_4^2U_0$ (table above). At the origin, $H^3$ supplies the smooth power cubed of $H=jk$, since $j$ and $k$ have the same order there. At a row-one label, $j-r$ and $k-(1-r)\equiv-(j-r)$ have the same order modulo the full smooth power of $n-1$. So $H^3H_1^2$ supplies its fifth power. Every $R_t$ is supported on primes at least five, so the smooth power multiplies the divisor. Finally $H^3H_1^2H_2<H^6\le n^{12}/4096$, and $R_t\ge n/120$ for $t=2,3,4$ gives $R_2^4R_3^3R_4^2\ge(n/120)^9$. $\square$

In exponents the four bounds are $6\tau<3-6\mu-5\nu$ and $5\sigma<3-6\mu-5\nu$. At the profiles this gives $\tau<.0867$ and $\sigma<.104$ in class 64, and $\sigma<.0667$ and $\tau<.08$ in class 9. These are the first column-order bounds at index five. They reuse a product that is already known.

**Curves of degree at most three find nothing more.** The [covering LP](../verification/quintic-tangent/qcover.py) takes all 1,145 lines and conics through the fifteen points, including the conics tangent to the row line at the site. Its curve-inequality optimum is exactly the exponent bound of Proposition 5 in all four cases. At the class-64 origin, adding 2,245 cubics changes neither the optimum nor the certificate value. These are cubics through nine points, and cubics through the site tangent to its row line and through seven more points. For class 64 at the origin, the dual weights are $1/3,1/6,1/6,1/3$ on $H$, $j(k-2)$, $(j-2)k$ and $H_1$, which multiply to $H^3H_1^2H_2$.

**Barrier.** For each case there is an exact Bézout certificate, with eleven conics and lines covering a group split $x$ at the given profile. The row line through the site carries the contact credit and covers the site only with its coefficient minus $\rho$. Every irreducible factor of every support curve satisfies its own inequality. Hence no polynomial of any degree, with any contact along the row line, excludes that split at the certified column order:

| Class, site | Certified, all degrees | Proposition 5 |
| --- | --- | --- |
| 64, origin ($\tau$) | $1/20$ | $.0867$ |
| 64, row one ($\sigma$) | $3/50$ | $.104$ |
| 9, origin ($\sigma$) | $1/40$ | $.0667$ |
| 9, row one ($\tau$) | $7/200$ | $.08$ |

The LP optima for the certificate are $.0506$, $.0614$, $.0294$ and $.0357$. Between those values and Proposition 5 the branch is unresolved. A cutting-plane search with polynomials of degree at most five, at $\tau=.07$ in class 64 at the origin, made eleven cuts in 33 minutes. All had contact $K\le1$. They are ordinary multiplicity curves that refine the split, not tangent polynomials. It then found no violator, so $\tau=.07$ survives every polynomial of degree at most five there. *Bounded search: the multiplicity enumeration had slack four and a 120-second cap per degree.*

So contact gives index five no analogue of the index-four tangent propositions in degree at most three. Its only gain is the smooth power already inside $H^3H_1^2H_2$. Moreover, at these profiles some group split survives every polynomial at every column order up to the certified values.

**Replay.** `py verification/check-quintic-contact.py` verifies the four certificates in `verification/quintic-tangent/cert_*.json` exactly. It recomputes every multiplicity, contact order and irreducible factor from the curves and takes about a second. The search scripts are `qcover.py` (curve family and both LPs), `qcubics.py`, `qcert.py` (certificate extraction) and `qsearch.py` (cutting-plane search), all in `verification/quintic-tangent/`.

## Replay and the exact cofactor boxes

Run `node verification/check-quintic-columns.mjs` for the product orders, rational bounds, covering and comparison of the exact symmetric low tests with the prime-by-prime tests on 61,582 pairs through $n=3000$. The local control $(n,j,p,t)=(2529,627,5,4)$ has $e=2$, quotient $N=101=(401)_5$, and column quotient $25=(100)_5$. It passes at this active $5^2$ block and gives $v_5(H_2)=6$. The inactive control $n=81,j=7$ has $5\Vert n-1$, which is omitted even though $7\bmod5>1$.

For a bounded actual-row test, write $n=P u_0,\ n-1=Q u_1$ with the indicated smooth powers $P,Q$ and full cofactors $u_0,u_1$, before possible removal of a factor five. Use the closed boxes $[.08,.12]\times[.38,.42]$ and $[.11,.15]\times[.32,.36]$ for $(\log_n u_0,\log_n u_1)$, respectively. In either box $u_0\le n^{.15}<\tfrac12 n^{.58}\le Q$ for $n\ge12$. Thus a power pair determines at most one candidate $u_0$, the least positive inverse of $P\bmod Q$.

For $n\le10^{1000}$ the [power-pair checker](../verification/check-quintic-power-pairs.mjs) enumerates $P\le10^{1000},\ Q\le10^{1000}-1$. It uses integer roots to express a bound $u_0\le n^{a/b}$ as $u_0^{b-a}\le P^a$, and similarly for the lower bound. After testing the residue class and both exact valuations it tests the row-one exponent by an integer comparison.

| Class | Exponent pairs | Exact rows in the first cofactor interval | Exact rows in both intervals |
| --- | ---: | ---: | ---: |
| $9\bmod72$ | 6,949,986 | 46,822 | 0 |
| $64\bmod72$ | 6,949,986 | 46,408 | 0 |

Run `node verification/check-quintic-power-pairs.mjs 1000`. The checker compares its inverse enumeration with direct rows through $n=100{,}000$, in the target boxes and in a wider control box. No row reaches a column test in the target boxes through $10^{1000}$. This is a bounded replay within Chhoda's reported exclusion. The next comparison is at eight, where the known carry restriction concerns a different distribution of the selected primes.
