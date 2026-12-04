# Tangent polynomials at rows zero and three, index four

*Queue item A3, 4–5 December 2026. Class $n\equiv48\pmod{72}$.* This note continues the [two-adic note](quartic-two-adic.md) and uses its notation: $n/3=2^au$, $n-3=3^{b+1}v$ with $b\ge1$, $Q_1=n-1$, $Q_2=(n-2)/2$, $Q_3=v$, and $k=n-j$. As in (4) of the [power-pair note](quartic-power-pairs.md#carries-at-both-selected-smooth-primes), put

$$
L=\max_{0\le r\le3}\gcd(3^b,j-r)=3^s ,
$$

and let $r_3$ be a label attaining it. Then $s\ge1$, because the four labels cover every residue modulo three. For a label $r$, let $G_r$ be the product of the prime-power components $p^e\Vert v$ with $j\equiv r\pmod{p^e}$. Thus $G_0G_3=E$ and $G_1G_2=I$.

There are five outcomes.

1. **Propositions 2 and 3** (algebraic proofs). They are the three-adic analogues of Proposition 1. A quartic $T$ and a quintic $U$ have contact four with the row $n=3$ at an interior and an endpoint label. They give $3^{5s}G_{r_3}^2<27n$ and $3^{5s}uG_{r_3}^2<1130n$, unless $v$ is at least of order $n^{1/5}$.
2. **Windows at small cofactors** (bounded experiment). For small $u,v$, the propositions cut the undecided $\sigma$-windows from $[1/6,1/4]$ to $[1/6,1/5]$ at interior labels, and from $[1/6,0.32]$ to $[1/6,1/5]$ at endpoint labels. Polynomials found up to degree six narrow them further, to about $0.18$ and $0.20$.
3. **No progress at the sample profile** (bounded experiment). At $u\sim n^{1/10},\ v\sim n^{3/10}$, no polynomial of degree at most six with multiplicities and three-adic contact excludes $\sigma\in\{0.148,0.15,0.16\}$ at interior labels. The same holds for $\sigma=0.145$ at endpoint labels. This meets the stop rule of A3 for the row-three windows at that profile.
4. **Proposition 4** (algebraic proof). A symmetric sextic $R$, the cubic companion of $Q$, gives $2^{\min(6t,a)}g_oI<n$. Together with Proposition 1 this gives $2^{12t}g_o^4v<4n^2/15$. That shrinks the two-adic window of A2 at $(\mu,\nu)=(0,0.3)$ from $[0.117,0.167]$ to $[0.117,0.140]$, and closes it at $(0.05,0.3)$ in the model.
5. **A correction to the A2 LP table** (error found). The certificate LP of A2 let the line $n=0$ both carry the two-adic weight and cover the origin. Corrected, its certified values drop at $\mu>0$. The exact barrier certificate is not affected. [Correction](#correction-to-the-a2-lp-table)

## Reductions

**Swap.** If $r_3=2$, put $j^*=k$. Since $3^{b+1}\mid n-3$, we have $k-1=(n-3)-(j-2)$, so $\gcd(3^b,k-1)=3^s$. For every rough component $p^e$ of $n-r$ with $r\le3$, the label of $k$ is $r$ minus the label of $j$. Hence $j^*$ satisfies the same low-label conditions, and its label at the maximal three-power is $1$. The components of $v$ with $j^*\equiv1$ are exactly $G_2$. Similarly $r_3=3$ becomes label $0$ for $j^*=k$, with $G_3$. Otherwise put $j^*=j$. In every case $u\mid j^*$, $3^s\mid j^*-r^*$ for the new label $r^*\in\{0,1\}$, $G_{r_3}\mid j^*-r^*$, and $5\le j^*\le n-5$.

**Transfer of multiplicities.** Let $F\in\mathbb Z[n,j]$ have multiplicity $m$ at the point $(r,\ell)$. If $p^e\mid n-r$ and $p^e\mid j-\ell$, then $p^{em}\mid F(n,j)$. This holds because the Taylor coefficients of $F$ at an integer point are integers, and every term has total degree at least $m$ in $n-r,\ j-\ell$. Rough components from different rows are coprime, and all are coprime to $6$.

**Three-adic orders.** Write $F$ in powers of $N=n-3$ and $J=j^*-r^*$. Since $v_3(N)=b+1$ and $v_3(J)\ge s$, $v_3F(n,j^*)$ is at least the minimum over terms $cN^\alpha J^\beta$ of $v_3(c)+\alpha(b+1)+\beta s$.

## Proposition 2: interior labels

Let

$$
\begin{aligned}
T={}&4j^4-4j^3n-4j^3+6j^2n^2-14j^2n+12j^2-jn^3-2jn^2+13jn-10j\\
&+n^4-6n^3+13n^2-12n+4 .
\end{aligned}
$$

$T$ is the unique quartic, up to scaling, with $T(3,j)=4(j-1)^4$, double points at $(1,0),(1,1),(2,0)$ and simple points at $(2,1),(2,2)$. Around $(3,1)$,

$$
T=4J^4+N\,(4+6J+10J^2-4J^3)+N^2(8+J+6J^2)+N^3(5-J)+N^4 .
$$

**Proposition 2.** Let $4<j\le n/2$ be a bad column in the class $n\equiv48\pmod{72}$ whose maximal three-power $L=3^s$ is attained at an interior label $r_3\in\{1,2\}$.

- (a) If $4s<b+1$, then $3^{5s}G_{r_3}^2<27n$.
- (b) If $4s\ge b+1$, then $3^sG_{r_3}^2<29v$, and hence $n-3<29^4v^5$.

In particular, if $v^5<(n-3)/29^4$, then $3^{5s}G_{r_3}^2<27n$.

*Proof.* Take $j^*$ as in the swap, so the label is $r^*=1$, and set

$$
P=T(n,j^*)\,(j^*-1)\,(2n-2-j^*).
$$

The line $2n-2-j$ passes through $(1,0)$ and $(2,2)$, and $j-1$ passes through $(1,1),(2,1),(3,1)$. So $P$ has multiplicity $3$ at both row-one points, $2$ at the three row-two points and $2$ at $(3,1)$. Every component of $Q_1=n-1$ has label $0$ or $1$, and every component of $Q_2$ has label $0$, $1$ or $2$. The transfer of multiplicities therefore gives $Q_1^3Q_2^2G_{r_3}^2\mid P$.

By the expansion, $v_3T(n,j^*)\ge\min(4s,b+1)$, with equality $4s$ when $4s<b+1$. Also $v_3(j^*-1)\ge s$. Hence

$$
3^{\,s+\min(4s,\,b+1)}\,Q_1^3Q_2^2G_{r_3}^2\ \mid\ P .
$$

Now the sizes. With $\theta=j/n\in[0,1]$, the top form of $T$ is $n^4f(\theta)$, where $f=4\theta^4-4\theta^3+6\theta^2-\theta+1$. Since $f''=48\theta^2-24\theta+12>0$, $f\le\max(f(0),f(1))=6$. Also $-4\theta^3+6\theta^2\ge2\theta^2$ on $[0,1]$, so $f\ge2\theta^2-\theta+1\ge7/8$. The cubic part of $T$ lies between $-26n^3$ and $-6n^3$, the quadratic part between $13n^2$ and $38n^2$, and the rest is $-10j-12n+4<0$. So $\frac78n^4-26n^3<T<6n^4$, and $T>0$ for $n\ge48$.

Also $j^*-1\ge4$, and $0<(j^*-1)(2n-2-j^*)<(n-1)^2$, since the product increases for $j^*<n-1/2$. Therefore $0<P<6n^4(n-1)^2$. Dividing by $Q_1^3Q_2^2=(n-1)^3(n-2)^2/4$ gives

$$
3^{\,s+\min(4s,b+1)}G_{r_3}^2<\frac{24n^4}{(n-1)(n-2)^2}<27n\qquad(n\ge48).
$$

This proves (a). In case (b), $3^{b+1}=(n-3)/v$ gives $3^sG_{r_3}^2<27nv/(n-3)<29v$. Then $(n-3)/v=3^{b+1}\le3^{4s}<(29v)^4$. $\square$

## Proposition 3: endpoint labels

Let

$$
\begin{aligned}
U={}&-4j^5+12j^4n+46j^3n^2-178j^3n+120j^3+23j^2n^3-184j^2n^2+435j^2n-270j^2\\
&+162jn^4-1149jn^3+2860jn^2-2983jn+1110j\\
&+4n^5-190n^4+1202n^3-2822n^2+2778n-972 .
\end{aligned}
$$

$U$ is the unique quintic, up to scaling, with the following properties:

- $U(3,j)=-4j^4(j-9)$;
- multiplicity $3$ at $(1,1)$, and $2$ at $(1,0),(2,1),(2,2)$;
- simple points at $(2,0)$ and $(3,0)$.

Around $(3,0)$, with $J=j$, it has pure part $36J^4-4J^5$. Its $N$-linear part is $-600N+650JN-48J^2N+98J^3N+12J^4N$. Every other term contains $N^2$.

**Proposition 3.** Let the bad column be as before, but with $L=3^s$ attained at an endpoint label $r_3\in\{0,3\}$, and put $s'=4s+\min(s,2)$.

- (a) If $s'<b+2$, then $3^{\,s+s'}u\,G_{r_3}^2<1130n$.
- (b) If $s'\ge b+2$, then $3^su\,G_{r_3}^2<402v$, and hence $n-3<3\cdot402^4v^5$.

*Proof.* Take $j^*$ as in the swap, so $r^*=0$, and set $P=j^*U(n,j^*)$. The line $j$ passes through the origin and $(1,0),(2,0),(3,0)$. So $P$ has multiplicity $1$ at the origin, $3$ at both row-one points, $2$ at the three row-two points and $2$ at $(3,0)$. With $u\mid j^*$, transfer gives $u\,Q_1^3Q_2^2G_{r_3}^2\mid P$.

From the expansion, the pure terms have three-adic order at least $\min(4s+2,5s)=s'$. Every term containing $N$ has order at least $b+2$: the term $-600N$ has order $(b+1)+1$, and the others contain $J$ or $N^2$. So $v_3U(n,j^*)\ge\min(s',b+2)$, and $v_3(j^*)\ge s$.

For the sizes, write $U=\sum_{i\le5}n^if_i(\theta)$ with $\theta=j/n\in[0,1]$. Then:

- $f_5=-4\theta^5+12\theta^4+46\theta^3+23\theta^2+162\theta+4$ increases from $4$ to $243$.
- $f_4\le-190$, $f_3\le4617$, $f_2\le-2822$ and $f_1\le3888$, so $U<243n^5$ for $n\ge25$.
- For the lower bound, $nf_5+f_4\ge4n-190\ge2$ termwise for $n\ge48$, and $n^3f_3+n^2f_2+nf_1+f_0\ge1202n^3-6076n^2>0$. So $U>0$.

Hence $0<P<243n^6$. Dividing by $Q_1^3Q_2^2$ gives

$$
3^{\,s+\min(s',b+2)}u\,G_{r_3}^2<\frac{972n^6}{(n-1)^3(n-2)^2}<1130n .
$$

In case (b), $3^{b+2}=3(n-3)/v$ gives $3^su\,G_{r_3}^2<1130nv/(3(n-3))<402v$. Then $(n-3)/v=3^{b+1}\le3^{s'-1}\le3^{4s+1}$. $\square$

### Comparison with the earlier bounds

Write $\mu,\nu,\sigma,\gamma,\varepsilon$ for $\log_n$ of $u,v,3^s,G_{r_3},E$. The earlier bounds on $\sigma$ are:

- (4) of the power-pair note: $2\mu+\nu+\sigma<2/3$.
- Inserting $L$ into (3) of the [column note](quartic-columns.md#a-cofactor-exclusion-at-every-height): $4\mu+\nu+\varepsilon+\sigma<1$ at interior labels, and $4\mu+\nu+\varepsilon+2\sigma<1$ at endpoint labels.

In case (a) the propositions give $5\sigma+2\gamma<1$ and $5\sigma+\mu+2\gamma<1$. With $\gamma=0$, Proposition 2 improves on (4) exactly when $2\mu+\nu<7/15$. Proposition 3 improves on (4) exactly when $27\mu+15\nu<7$.

- With $u,v$ bounded, the earlier bounds give $\sigma<2/3$, and the listed curves give $1/4$ and $0.32$. The propositions give $\sigma<1/5$ at both kinds of label.
- At the sample profile $(0.1,0.3)$, the propositions give $0.2$ and $0.18$, which is weaker than the earlier $0.167$ and $0.15$.

Case (b) needs $\nu\ge1/5-o(1)$, and then $(1-\nu)/4\lesssim\sigma\lesssim\nu$.

**What they do not do.** The propositions bound the three-adic carry $s$, and through $G_{r_3}$ the rough part of row three at the same label. They give no common prime $p\ge4$ and do not exclude a column by themselves. They are inputs to the joint system with Proposition 1 and the column model.

## Proposition 4: a two-adic sextic

Let

$$
R=-12H^3+6n(n-1)H^2-3n(n-1)^2(n-2)H+n(n-1)^3(n-2)^2 ,\qquad R(0,j)=12j^6 .
$$

The two-adic tangent search of A2, extended to degree six at $(\mu,\nu)=(0,0.3)$ and $\tau=0.15$, finds it as the unique sextic with contact six with $n=0$ at the origin and the following multiplicities: $3$ at both row-one points, $2$ at the three row-two points, and $1$ at the interior row-three points $(3,1),(3,2)$. Compare $Q=4H^2-2n(n-1)H+n(n-1)^2(n-2)$.

**Proposition 4.** Every bad column $4<j\le n/2$ in the class $n\equiv48\pmod{72}$ satisfies

$$
\boxed{\;2^{\min(6t,a)}\,g_o\,I<n.\;}
\tag{2}
$$

If $6t\ge a$, then $I=1$ and $g_o=u$.

*Proof.* The transfer of multiplicities gives $Q_1^3Q_2^2I\mid R$. The origin has multiplicity one, so every odd prime power dividing both $n$ and $j$ divides $R$, and $g_o\mid R$. These factors are pairwise coprime.

For the two-adic order, Proposition 1's proof gives $t<a$, so $v_2(H)=2t$. The four terms of $R$ have orders $6t+2$, $a+4t+1$, $a+2t+1$ and $a+2$, using $v_2(n-1)=0$ and $v_2(n-2)=1$. Hence $v_2(R)\ge\min(6t,a)+2$, with equality $6t+2$ when $6t<a$.

For the size, $\partial R/\partial H=-36H^2+12n(n-1)H-3n(n-1)^2(n-2)$ has discriminant $-288n(n-3)(n-1)^2<0$, so $R$ decreases in $H$. On $0<H\le n^2/4$,

$$
R(n,n^2/4)\le R<R(n,0)=n(n-1)^3(n-2)^2=4n\,Q_1^3Q_2^2 .
$$

Here $64R(n,n^2/4)=28n^6-280n^5+976n^4-1504n^3+1024n^2-256n$. After substituting $n=48+m$, every coefficient is positive, so $R>0$. Dividing $2^{\min(6t,a)+2}g_oQ_1^3Q_2^2I\le R$ by $4Q_1^3Q_2^2$ proves (2). If $6t\ge a$, then $2^a=n/(3u)$ gives $g_oI<3u$. Since $u\mid g_o$ and $g_o/u$ is odd, $g_o=u$ and $I=1$. $\square$

**Combinations.** Multiplying (2) by (1) of the two-adic note, and using $EI=v$, gives $2^{12t}g_o^4v<4n^2/15$ when $6t<a$. Multiplying (2) by (3) of the [column note](quartic-columns.md#a-cofactor-exclusion-at-every-height) gives $2^{10t}g_o^5v^2<n^2/15$. In exponents:

$$
12\tau+4\mu+\nu<2,\qquad 10\tau+5\mu+2\nu<2 .
$$

For example, at $(\mu,\nu)=(0,0.3)$ the first gives $\tau<0.142$ and the second $\tau<0.14$. Before, Proposition 1 gave $0.167$ and the earlier bounds $0.175$. At the sample profile $(0.1,0.3)$ they give $0.108$ and $0.09$, so the barrier $\tau<3/40$ of A2 stands.

**Not a closure.** Like Proposition 1, (2) bounds $t$ and says nothing about columns with odd $j$. R also makes sense at index three. Whether it improves the cubic two-adic bounds (19) and (20) there has not been checked.

## Correction to the A2 LP table

The certificate LP (`joint.py`) of the [two-adic note](quartic-two-adic.md#bounded-lp-exploration) used the line $n=0$ with weight $\lambda_n\ge\tau$ to carry the two-adic weight. It also let the full $\lambda_n$ cover the origin. Bézout's inequality for that line, $I_O(F,\{n=0\})\le\deg F$, pays for only one of the two. Since $I_O\ge m_O$, the valid coverage at the origin is $\lambda_n-\tau$. The same applies to the line $n=3$ and $\sigma$ at $(3,r_3)$.

A2's table already showed the error: at $(0.05,0.1)$ it listed a certified $0.150$, but Proposition 1 excludes $\tau>0.142$ there. The corrected script is in the LP folder. Its values are in the table below. The exact barrier certificate at the sample profile never uses the line $n$ for coverage, so it is unchanged. The three-adic certified values in A2 and here are also unchanged.

## Bounded LP exploration

*Status: bounded experiment with floating-point LPs, in the model of the [two-adic note](quartic-two-adic.md#the-barrier-at-the-sample-profile). The tangent search enumerates multiplicity vectors whose number of linear conditions exceeds the number of monomials by at most six. Realizability is tested by a modular rank and confirmed with a second prime.*

**Small cofactors.** These are thresholds for $\sigma$ with $\tau=0$. The certified value comes from a Bézout certificate, below which no polynomial helps. "Found" adds every tangent polynomial that the cutting-plane searches located.

| $(\mu,\nu)$ | label | certified | listed curves | with $T$ or $U$ | with all found, degree $\le6$ |
| --- | --- | ---: | ---: | ---: | ---: |
| $(0,0.05)$ | interior | 0.167 | 0.250 | 0.200 | 0.182 |
| $(0,0.1)$ | interior | 0.167 | 0.250 | 0.200 | 0.182 |
| $(0,0.2)$ | interior | 0.167 | 0.250 | 0.200 | 0.188 |
| $(0.1,0.1)$ | interior | 0.150 | 0.243 | 0.200 | 0.182 |
| $(0,0.1)$ | endpoint | 0.167 | 0.317 | 0.200 | 0.200 |
| $(0.1,0.1)$ | endpoint | 0.140 | 0.233 | 0.180 | 0.180 |

At interior labels the best combination found is

$$
(j-1)\,T^3F_5F_6 ,\qquad\text{degree }24,
$$

where:

- $F_5$ is the unique quintic with $F_5(3,j)=4(j-6)(j-1)^4$ and multiplicities $(3,2;1,2,2)$ on rows one and two;
- $F_6$ is the unique sextic with $F_6(3,j)=-4(j-8)(j-1)^5$ and multiplicities $(3,3;1,2,3)$.

It forces $3^{22s}<Cn^4$, i.e. $\sigma<2/11\approx0.182$ once $5s<b+1$. This is not a proposition. The top form of $F_5$ changes sign on $[0,1]$, so the bound fails on the curve $F_5=0$, and its integral points have not been controlled. The interior window at small cofactors is therefore $[1/6,1/5]$ by proof, and about $[1/6,0.182]$ against polynomials up to degree six.

**Sample profile.** At $(\mu,\nu)=(1/10,3/10)$, with $T$ added to the listed curves, the search finds no violator of degree at most six at interior labels for $\sigma=0.148$, $0.15$ and $0.16$. At endpoint labels it finds none for $\sigma=0.145$. The degree-five search had found only $T$. So the windows $[0.144,0.167]$ (interior) and $[0.14,0.15]$ (endpoint) survive every polynomial up to degree six in this model. This meets the stop rule of A3 for row three.

**Row zero, two-adic.** These are thresholds for $\tau$ with $\sigma=0$, using the corrected certified values.

| $(\mu,\nu)$ | certified | listed curves | with $Q$ | with $Q$ and $R$ |
| --- | ---: | ---: | ---: | ---: |
| $(0,0.1)$ | 0.150 | 0.225 | 0.167 | 0.158 |
| $(0,0.3)$ | 0.117 | 0.175 | 0.167 | 0.140 |
| $(0.05,0.1)$ | 0.142 | 0.175 | 0.142 | 0.142 |
| $(0.05,0.3)$ | 0.115 | 0.125 | 0.125 | 0.115 |
| $(0.1,0.1)$ | 0.117 | 0.125 | 0.117 | 0.117 |
| $(0.1,0.2\text{–}0.4)$, $(0.15,0.1\text{–}0.3)$ | equal to the bound | $1/4-\mu-\nu/4$ | same | same |

With $Q$ and $R$ included, the search finds no further violator of degree at most six at $(0,0.1)$ for $\tau=0.154$, or at $(0,0.3)$ for $\tau=0.13$. The open two-adic windows in the model are $[0.150,0.158]$ at $(0,0.1)$ and $[0.117,0.140]$ at $(0,0.3)$.

## Replay

- `node verification/check-quartic-row-three.mjs 3000` runs in about two seconds. It checks:
  - the restrictions, expansions and multiplicities of $T$, $U$ and both products, by exact Taylor shifts;
  - the three-adic lower bounds $\min(4s,b+1)$ and $\min(s',b+2)$ for $1\le s\le b\le30$;
  - the size bounds exhaustively for $48\le n\le400$, and on a grid of larger heights up to $10^{40}$;
  - the numerical constants;
  - 3,000 constructed class-48 columns with every rough low-label congruence on rows zero to three. For each, $r_3$ and $s$ are computed from the definition of $L$, and the divisibility of Proposition 2 or 3 is tested exactly for every label attaining $L$.
  - for $R$: the identity in $H$, the multiplicities, the discriminant, the positivity polynomial, and 3,000 further constructed columns testing $2^{\min(6t,a)+2}g_oQ_1^3Q_2^2I\mid R$ exactly, with $v_2R=6t+2$ when $6t<a$.

  The columns are constructed by the CRT, so they test the divisibility and are not bad pairs.
- The LP exploration uses the scripts in [quartic-two-adic-lp](../verification/quartic-two-adic-lp/), with `tangent6.py`, `thr_found.py`, `dualR.py` and `solve_tangent.py` added, and with `joint.py` corrected. Run them from a copy of that folder after `py curves2.py`:
  1. Run `py tangent6.py 1/10 3/10 0.16 1 6 6 T` for the interior search at the sample profile, with $T$ included.
  2. Run `py tangent6.py 1/10 3/10 0.145 0 6` for endpoint labels.
  3. Run `py tangent6.py 0 1/10 0.19 1 5 6 T` and `py tangent6.py 0 1/10 0.2 0 5` at small cofactors. Then run `py thr_found.py` on their logs.
  4. Run `py solve_tangent.py` to rebuild $T$, $U$, $F_5$ and $F_6$ from their conditions.
  5. Run `py dualR.py 0 3/10 0.15` for the excluding combination $HQR$ and the row-zero thresholds. Run `py tangent6.py 0 3/10 0.15 -1 6` for the row-zero search that finds $R$. Run `py tangent6.py 0 3/10 0.13 -1 6 6 T`, with $Q$ and $R$ included, for the check up to degree six.
