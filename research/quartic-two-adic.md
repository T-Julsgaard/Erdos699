# The two-adic column order at index four

*Queue item A2, 4 December 2026. Class $n\equiv48\pmod{72}$.* This note uses the [quartic column notation](quartic-columns.md): $n/3=2^au$, $(n-3)/3=3^bv$, $Q_1=n-1$, $Q_2=(n-2)/2=BM$, $Q_3=v=EI$. Put $t=v_2(j)$ and $g=\gcd(n,j)$, and let $g_o$ be the odd part of $g$. Then $u\mid g_o$, and $g_o$ also contains $3$ when $3\mid j$.

There are two outcomes.

1. **Proposition 1** (algebraic proof). The cubic polynomial $Q$ also works at index four and gives a new bound on $2^t$.
2. **A barrier** (replayed certificate). At the queue's sample profile $u\sim n^{1/10},\ v\sim n^{3/10}$, no polynomial, with any multiplicities and two-adic or three-adic orders, improves on the existing bound for $t$.

The proposition is stronger than the earlier bounds exactly when $u$ and $v$ are both small. Neither outcome touches columns with odd $j$.

## Proposition 1

Use the polynomial of the [cubic note](cubic-quotients.md#a-positive-polynomial-bounds-the-two-adic-column-order):

$$
Q=4H^2-2n(n-1)H+n(n-1)^2(n-2)=n(n-2)\big((n-1)^2-H\big)-HD^2,\qquad Q(0,j)=4j^4 .
$$

**Proposition 1.** Every bad column $4<j\le n/2$ in the class $n\equiv48\pmod{72}$ satisfies

$$
\boxed{\;2^{6t}\,g_o^3\,E<\frac{n^3}{4(n-1)(n-2)}<\frac{4n}{15}.\;}
\tag{1}
$$

In particular $2^{6t}u^3E<4n/15$.

*Proof.* First, (5) of the [power-pair note](quartic-power-pairs.md#carries-at-both-selected-smooth-primes) gives $2^a/\gcd(2^a,j)>1$. Hence $t<a$, $v_2(k)=t$ and $v_2(H)=2t$.

The three terms of $Q$ have two-adic orders $4t+2$, $a+1+2t$ and $a+1$. This uses that $n-1$ is odd and $v_2(n-2)=1$.

Next come the odd divisors. The row-one labels give $Q_1\mid H$, so $Q_1^2\mid Q$. The endpoint group $B$ divides both $H$ and $n-2$, so $B\mid Q$. The middle group gives $M^2\mid Q$ by the second expression for $Q$, since $M\mid n-2,\ D$ and $(n-1)^2\equiv H\equiv1\bmod M$. The row-three endpoints give $E\mid H$. Finally $g^2\mid H$, and $g_o$ divides each term of $Q$. These odd factors are pairwise coprime: $g_o\mid n$, while $Q_1,Q_2,E$ are rough parts of $n-1,n-2,n-3$.

Suppose first that $4t+2\ge a+1$. Then $v_2(Q)\ge a+1$, and $a\ge3$ forces $t\ge1$. The product $HQ$ is divisible by $2^{2t+a+1}g_o^3Q_1^3Q_2^2E$. The size bounds below then give $2^{2t+a-1}g_o^3E<n^3/(4(n-1)(n-2))$. With $2^a=n/(3u)$ and $g_o\ge u$, this gives $2^{2t}u^2<3n^2/(2(n-1)(n-2))<2$ for $n\ge48$, which contradicts $t\ge1$.

Hence $4t+2<a+1$. The first term of $Q$ then has the strictly smallest order, so $v_2(Q)=4t+2$, and

$$
2^{6t+2}g_o^3Q_1^3Q_2^2E\mid HQ .
$$

The discriminant of $Q$ in $H$ is $4n(n-1)^2(8-3n)<0$, so $Q>0$. Since $2H<n(n-1)$, also $Q<n(n-1)^2(n-2)$. With $H\le n^2/4$ this gives $0<HQ<n^3(n-1)^2(n-2)/4$. Substituting $Q_1=n-1$ and $Q_2^2=(n-2)^2/4$ proves (1). The constant $4n/15$ uses $n\ge48$, where the ratio $n^2/((n-1)(n-2))$ is largest. $\square$

### Comparison with the earlier bounds

Write $\mu,\nu,\tau,\varepsilon$ for $\log_n$ of $u,v,2^t,E$, and use $g\ge2^tu$. The earlier bounds are:

- $4(\mu+\tau)+\nu+\varepsilon<1$, from $g^4vE<n/15$ in (3) of the [column note](quartic-columns.md#a-cofactor-exclusion-at-every-height);
- $6(\mu+\tau)+3\nu<2$, from (3) of the [power-pair note](quartic-power-pairs.md#the-complementary-conic-divisor).

Proposition 1 gives $6\tau+3\mu+\varepsilon<1$. It is stronger than the first bound exactly when $6\mu+3\nu+\varepsilon<1$, and stronger than the second when $3\mu+3\nu<1+\varepsilon$. Some examples:

- With $u,v,E$ bounded, the earlier bounds give $\tau<1/4$, and (1) gives $\tau<1/6$.
- At $(\mu,\nu)=(0.05,0.1)$ the threshold falls from $0.175$ to $0.142$.
- At the sample profile $(0.1,0.3)$, (1) gives only $\tau<0.117$, weaker than the earlier $\tau<0.075$. See the barrier below.

**What (1) does not do.** It bounds the column order $t$ only. Columns with odd $j$ have $\tau=0$ and are untouched. For odd $j$, exactly one of $j-1,k-1$ has two-adic order one, because $v_2(n-2)=1$. The other can have order two, so no shifted two-adic order is forced. The quartic analogue of (20) at index three would need a polynomial tangent to $n=0$ at $(0,1)$. That case was not computed.

## The barrier at the sample profile

**Model.** A polynomial $F(n,j)$ of degree $d$ excludes a column when the forced divisor of $F(n,j)$ exceeds $n^d$ in size. Assume $F(n,j)\ne0$ and $|F(n,j)|\ll n^d$. The divisor comes from three sources:

- **Rough groups.** Each group of row $r\in\{0,1,2,3\}$ at label $\ell$ contributes its size raised to $m_{(r,\ell)}(F)$, the multiplicity of $F$ at the point $(r,\ell)$. The row-zero point is the origin, carrying $u$.
- **Two-adic order.** $v_2F(n,j)$ is at least the minimum over monomials $n^\alpha j^\beta$ of $\alpha a+\beta t$.
- **Three-adic order.** At row three, the order is at least the minimum over monomials $(n-3)^\alpha(j-r_3)^\beta$ of $\alpha(b+1)+\beta s$. Here $3^s=\gcd(3^b,j-r_3)$ at the label $r_3$ attaining $L$ in (4) of the [power-pair note](quartic-power-pairs.md#carries-at-both-selected-smooth-primes).

In exponents, the ten group sizes form a vector $x$. Its row sums are $\mu,1,1,\nu$, which the adversary may split freely, together with $\tau$ and $\sigma=\log_n3^s$. Quotient-digit lifts such as $W$ and $L$ in the [invariant note](canonical-blocks.md) lie outside the model, exactly as for the monomial barrier (21) at index three.

**Certificate.** Take $(\mu,\nu,\tau,\sigma)=(1/10,\,3/10,\,3/40,\,0)$ and the split

$$
x=\Big(\tfrac1{10};\ \tfrac12,\tfrac12;\ \tfrac{13}{40},\tfrac7{20},\tfrac{13}{40};\ 0,\tfrac3{20},\tfrac3{20},0\Big),
$$

listed as origin; row one; row two; row three. Use the support curves and weights

| Curve | $n$ | $j$ | $n-j$ | $j-1$ | $n-j-1$ | $n-1$ | $n-2$ | $G=j^2-jn+n^2-3n+2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\lambda$ | $3/40$ | $1/20$ | $1/20$ | $3/40$ | $3/40$ | $3/10$ | $1/5$ | $3/40$ |

Then $\sum\lambda_C\deg C=39/40$, and the curves other than $n$ cover $x$ at every one of the ten points. The line $n$ carries the two-adic weight: for $F$ prime to $n$, the two-adic order is at most $\tau\cdot\operatorname{ord}_JF(0,J)=\tau\,I_O(F,\{n=0\})$. Each support curve satisfies its own inequality. The lines $j$, $n-j$, $j-1$, $n-j-1$, $n-1$, $n-2$ and $n$ are tight at degree one, and $G$ gives $39/20<2$.

By Bézout's theorem applied to each support curve, every $F$ with no support component has total contribution at most $\frac{39}{40}\deg F$. Support components contribute at most their degree, and $n-3$ is neutral. Hence **no polynomial excludes this split**. Moreover the earlier bound $4(\mu+\tau)+\nu<1$ already excludes $\tau>3/40$ at this profile. The two-adic polynomial route therefore gives nothing new at the sample profile, and in particular nothing at $\tau=0$. This is the quartic analogue of the monomial barrier (21), and it meets the second checkpoint of A2. [Exact replay](../verification/check-quartic-two-adic.mjs)

## Bounded LP exploration

*Status: bounded experiment, floating-point LP. Not a proof except where the table states a certified value that matches.*

The curve list contains:

- all irreducible lines, conics and cubics through the ten points with a unique member for a prescribed set of simple points and at most one double point (72 curves);
- the tangent polynomials found by the cutting-plane search below.

For each profile, an upper value is the largest $\tau$ for which some split satisfies every listed inequality. A certified value comes from a joint LP for a split together with a Bézout certificate, as above.

| $\mu$ | $\nu$ | Certified $\tau$ | Listed-curve bound | Earlier bound |
| ---: | ---: | ---: | ---: | ---: |
| 0.00 | 0.30 | 0.117 | 0.175 | 0.175 |
| 0.05 | 0.10 | ~~0.150~~ 0.142 | 0.175 | 0.175 |
| 0.05 | 0.30 | ~~0.117~~ 0.115 | 0.125 | 0.125 |
| 0.10 | 0.10 | ~~equal to the bound~~ 0.117 | 0.125 | 0.125 |
| 0.10 | 0.20–0.40 | equal to the bound | $1/4-\mu-\nu/4$ | same |
| 0.15 | 0.10–0.30 | equal to the bound | $1/4-\mu-\nu/4$ | same |

**Correction, 5 December 2026.** The struck values came from a certificate LP that let the line $n=0$ both carry $\tau$ and cover the origin. The corrected values are shown. At $(0.05,0.1)$ and $(0.1,0.1)$ the corrected barrier equals Proposition 1, so (1) is optimal there in this model. The exact barrier certificate below is unaffected. [Correction and updated table](quartic-row-three.md#correction-to-the-a2-lp-table)

On this grid, and without tangent curves, the listed-curve bound never beats the earlier bounds. Where the certified value is smaller, the model is undecided, and that is where $Q$ helps.

At $(\mu,\nu)=(0,0.3)$ a search of degree at most four, for multiplicities plus contact order along $n=0$, finds $Q$. Its multiplicities are $(2,2)$ on row one and $(1,2,1)$ on row two, with contact four at the origin. The dual LP shows that the excluding combination is exactly $HQ$, which is (1). It excludes $\tau=0.17$. The value $\tau=0.15$ survives every polynomial of degree at most four. At degree six the sextic $R$ excludes it, and the window shrinks to $[0.117,0.140]$. [Proposition 4](quartic-row-three.md#proposition-4-a-two-adic-sextic)

**Three-adic lead at row three.** In this class $3^{b+1}\Vert n-3$, with $3^b$ of order $n^{0.7}$ at the sample profile. So row three plays the part that row zero plays at index three. With $\tau=0$ the results are:

- For endpoint labels $r_3\in\{0,3\}$: listed curves give $\sigma<0.15$, which is the earlier $g^4(vL)(EL)$ bound, and the certificate reaches $0.14$.
- For interior labels: listed curves give $0.167$, which is (4) of the power-pair note, and the certificate reaches $0.144$.

A degree-four polynomial $T$ with $T(3,j)=4(j-1)^4$, with double points at $(1,0),(1,1),(2,0)$ and simple points at $(2,1),(2,2),(3,1)$, cuts off some splits at $r_3=1$. But splits survive all degree-four polynomials at $\sigma=0.146,\ 0.152,\ 0.158,\ 0.164$. The same structure, with the primes swapped, puts the two-adic order at row three in the class $27\bmod72$. This is queue item A3.

## Replay

- `node verification/check-quartic-two-adic.mjs 2000` runs in a few seconds. It checks:
  - the identities for $Q$ on a grid;
  - 2,000 constructed class-48 columns that satisfy every rough low-label congruence on rows zero to three, testing $2^{6t+2}g_o^3Q_1^3Q_2^2E\mid HQ$ and $v_2(Q)=4t+2$ exactly;
  - the barrier certificate in exact rational arithmetic, with every multiplicity recomputed by Taylor shifts.

  The columns are constructed by the CRT, so they test the divisibility and are not bad pairs.
- The LP exploration is in [quartic-two-adic-lp](../verification/quartic-two-adic-lp/). It needs Python with SciPy and SymPy. Run it from a copy of that folder, since the scripts write cache files:
  1. Run `py curves2.py` to build the curve list.
  2. Run `py joint.py 1/10 3/10` for the certified and listed thresholds. Change the arguments for other profiles.
  3. Run `py tangent_any.py 0 3/10 0.17 -1 4` for the row-zero tangent search, which finds $Q$. Use `py tangent.py 1/10 3/10 0.16 1 4` for row three.
  4. Run `py dualQ.py 0 3/10 0.17` to show the excluding combination $HQ$.
