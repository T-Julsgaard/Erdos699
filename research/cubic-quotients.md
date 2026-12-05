# Quotient lifts and small groups at index three

For a bad cubic pair use the established reductions $n=2^h u$, $u$ odd, $h\ge2$, $3u^3<2^h$, and $4\le j< n/2$. Put $k=n-j,\ D=k-j,\ H=jk,\ H_1=(j-1)(k-1)$ and $M=(n-2)/2$. The three nonempty groups $C_0,C_1,C_2$ partition the full odd prime powers of $M$ according to $j\bmod p^e=0,1,2$. An inactive component $3^1$ still has one of the three labels. Use

$$
B=C_1,\quad A=C_0C_2,\quad \frac{H}{n-1}=\frac{\kappa}{\lambda},
\quad \lambda\in\{1,3\},\quad Q_1=\frac{n-1}{\lambda}.
$$

The fraction is reduced. If $\lambda=3$, then $v_3(n-1)=1$ and $j,k\equiv2\bmod3$. The latter follows since $n\equiv1\bmod3$ and $3\nmid H$. In all cases $Q_1\mid H,H_1$, and the prime powers of $Q_1$ split into the two labels on $n-1$. This notation includes a possible inactive factor $3$ in $Q_1$ exactly when the actual column permits it. [Cubic reductions and original group bounds](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/cubic_residue_groups.md)

## What the actual quotient digits give

Let $g=\gcd(n,j)$. For active odd full components $p^e$ on row zero and in the middle group $B$ on row two, use $N=(n-t)/p^e$ and $f_p=v_p(N-1)$. A bad column has $N>1$ whenever this test is used, since the two shifted quotients are positive and sum to $N$. Put $W_0,W_1$ equal to the respective products of $p^{f_p}$. At these labels both shifted column coordinates contain $p^e$. If the quotient of $N$ encodes one in its first $f_p$ digits, one shifted column coordinate contains an extra factor $p^{f_p}$. This uses the same [quotient lift as at four](canonical-blocks.md#keeping-extra-rough-factors-from-the-actual-column). No extra factor is assigned at inactive $3^1$.

The two divisibilities retaining these factors are

$$
g^2 Q_1 A W_0\mid H,\qquad Q_1B^2W_1\mid H_1 .
\tag{1}
$$

For example, the adjacent row identity with groups from $n-1,n-2$ places the row-one label-zero group together with $B$ in $k-1$, and the label-one group together with $B$ in $j-1$. The same $j$ also chooses which of these factors receives each lift in $W_1$. Taking their product retains $Q_1B^2W_1$. In the first condition $g$ divides both coordinates, and the two outer groups each divide one of them. The odd rough parts of the distinct rows are coprime, and $g$ is coprime to $Q_1,M$.

By multiplying (1) with powers two and one, respectively, and using $H\le n^2/4,\ H_1\le(n-2)^2/4$, one obtains

$$
\boxed{g^4 W_0^2 W_1\le\frac{\lambda^3n^4}{16(n-1)^3}
<\frac{\lambda^3 n}{8},\qquad B>\frac{g^2W_0}{\lambda}.}
\tag{2}
$$

The lower bound for $B$ follows from $A=M/B$ in the first condition, since $2(n-1)(n-2)>n^2$ at $n\ge8$. The second condition also gives $B^2W_1\le\lambda(n-2)^2/(4(n-1))$.

In particular there is no bad pair with $g\ge n^{1/5}$ and $W_1\ge B/3$. Under these hypotheses (2) gives $g^6W_0^3<3\lambda^4 n/8$, hence $n<(243/8)^5<30{,}000{,}000$. The bounded replay below covers that range under the known cubic reduction. One sufficient condition for $W_1\ge B/3$ is $N\equiv1\bmod p^e$ at every active component of the middle group. The factor three allows for its possibly inactive component. This excludes a specified mix of a large actual column gcd and deep low quotient digits. It leaves branches with small $g$ or small $W_1$.

### Quotient and remainder of the column

*Status: algebraic proof. Queue item B7, 5 December 2026. The elimination step is the one used in the dcanter64 repository for its band $T\le16$.* Write $n=Qj+R$ with $Q=\lfloor n/j\rfloor\ge2$ and $0\le R<j$. If a group $G$ divides $n-t$ and $j-s$, then it divides $(n-t)-Q(j-s)=Qs+R-t$. Applied to the low-label groups of the cubic model, this gives

$$
\frac u\eta\mid R,\qquad U\mid R-1,\quad V\mid Q+R-1,\qquad C_0\mid R-2,\quad B\mid Q+R-2,\quad C_2\mid 2Q+R-2,
\tag{32}
$$

where $Q_1=UV$ with $U\mid j$ and $V\mid j-1$.

**Proposition 8.** Every bad cubic column has $R\ge13$, $C_0\mid R-2$, and

$$
n-1\le3(R-1)(Q+R-1).
$$

Consequently $R>\min\bigl(j/12,\sqrt{(n-1)/12}\bigr)$: the remainder of $n$ modulo the column is never small.

*Proof.* $C_0\ge11$ at every height ([all-height exclusion](#all-height-exclusion-of-the-three-small-branches)). So $R=1$ is impossible, because $C_0\mid-1$. If $R\ne2$, then $C_0\le|R-2|$ forces $R\ge13$. If $R\ne1$, then $U$ and $V$ are coprime divisors of the nonzero numbers $R-1$ and $Q+R-1$, and $n-1=\lambda UV$ with $\lambda\le3$. This gives the displayed bound. For $R=0$ it reads $n-1\le3(Q-1)<3n/j$, and for $R=2$, where $U=1$, it reads $n-1\le3(Q+1)$. Both contradict $j\ge4$. For the consequence, $n-1<3R\,n/j+3R^2$. If $R\le j/12$ and $R\le\sqrt{(n-1)/12}$, the right side is at most $n/4+(n-1)/4<n-1$. $\square$

*Consequences.*

1. The dcanter64 band $T=R+2(Q-1)\le16$ has $Q\le9$ and $R\le14$. Proposition 8 then gives $n\le3\cdot13\cdot15+1=586$, far below the dyadic reduction $h\ge61$. So their band claim at three is implied here. Their stronger statement, with no dyadic input, is a finite check that was not replayed.
2. Each fixed pair $(Q,R)$ with $R\ne1$ leaves only rows with $n\le3|R-1|(Q+R-1)+1$. Any family of columns with bounded quotient and remainder is therefore excluded at large heights.
3. The divisibilities (32) on rows one and two follow from the low labels alone. So every relaxed column satisfies them, and Proposition 8 cannot exclude a range of columns by itself. The rational family (29) is an example: all 5,555 admissible members with $y\le10^5$ satisfy Proposition 8, with $Q=2$ and $R/j\ge.6459$ (B10, 5 December 2026, a bounded check). The only row-zero content of (32) is $g\mid R$, and (19)–(22) bound $g$ through $B$ and the two-adic orders without involving $R$. A range exclusion therefore needs a row-zero input beyond $g\mid R$, as B1 already indicated.

## Lifts on the row at $n-1$

For each active $p^e\Vert n-1$, put $N=(n-1)/p^e$ and $f_p=v_p(N-1)$. Write $j=p^e a+r$ and $k=p^e b+1-r$, where $r\in\{0,1\}$. Then $a+b=N$, with no carries in base $p$. If $f_p>0$, the low $f_p$ digits of $N$ represent one. Thus one of $a,b$ is zero modulo $p^{f_p}$, and the other is one modulo $p^{f_p}$. When $r=0$, a lift in $a$ increases the order of $H$, while a lift in $b$ increases the order of $H_1$. When $r=1$, the assignments reverse. Each active component contributes its full $p^e$ to both products before the lift. The range of $j,k$ gives $a,b>0$, so $N>1$.

Let $L_0,L_1$ be the products of the additional powers $p^{f_p}$ assigned to $H,H_1$, respectively, and write $L=L_0L_1$. Unlike the split, $L$ depends only on the row. Assign no lift at an inactive three. With $T=2^{v_2(H_1)}$, the strengthened divisibilities are

$$
g^2 Q_1 A W_0L_0\mid H,\qquad T Q_1 B^2 W_1 L_1\mid H_1.
$$

The new odd powers extend the corresponding prime powers of $Q_1$. Their prime support is disjoint from $n(n-2)$, and $T$ is coprime to all the other factors in the second product. Use the first divisibility twice and the second once as in (2) to get

$$
g^4 T W_0^2 W_1 L L_0\le \frac{\lambda^3 n^4}{16(n-1)^3}.
\tag{7}
$$

If $j$ is even, $g\ge2$. If $j$ is odd, the dyadic reduction gives $n\equiv0\pmod8$, since $h=2$ would give only $n=4$. Hence $H_1\equiv1-j^2\equiv0\pmod8$. Thus $g^4T\ge8$ in either case. Let $\mu=3$ if $v_3(n-1)=1$ and $\mu=1$ otherwise, and let $R=(n-1)/\mu$ be the active part of $n-1$. Then

$$
\frac{L}{R}
\le \frac{\lambda^3\mu}{128 W_0^2 W_1 L_0}
       \left(\frac{n}{n-1}\right)^4
<1.
\tag{8}
$$

For the strict inequality use $\lambda^3\mu\le81$ and $81\cdot16^4<128\cdot15^4$. The bounded replay has already covered $n<16$. In particular every cubic counterexample has an active $p^e\Vert n-1$ with $(n-1)/p^e\not\equiv1\pmod{p^e}$. The stronger test (7) can reject a row using $L$ and the admissible gcd before tracking the side of each lift. The proof leaves rows with insufficient lifted mass, including the case $L=1$.

### Stronger restriction on the odd cofactor

Let $\eta=3$ if $v_3(n)=1$ and $3\nmid j$, and $\eta=1$ otherwise. The active row-zero labels imply $u/\eta\mid g$. In the exceptional case $\eta=3$, $n\equiv0\pmod3$ also implies $H_1\equiv 1-j^2\equiv0\pmod3$. This factor is coprime to $T Q_1 B^2 W_1 L_1$, so $\eta$ can be inserted in the second divisibility before taking products. With $w=2^{v_2(g)}$, we now have $w^4T\ge8$ and $g\ge wu/\eta$. It follows that

$$
u^4 W_0^2 W_1 L L_0
 \le \frac{(\lambda\eta)^3 n^4}{128(n-1)^3}.
\tag{9}
$$

Define $\nu=3$ if either $v_3(n)=1$ or $v_3(n-1)=1$, and $\nu=1$ otherwise. The two events occur on disjoint rows, and $\lambda\eta\le\nu$. Both $W_0$ and $L$ depend only on $n$. Therefore one can reject a row before constructing any column whenever

$$
128(n-1)^3 u^4 W_0^2 L>\nu^3 n^4.
\tag{10}
$$

In particular (9) implies $2^h>(14/3)u^3$ for $n\ge256$, using $128\cdot255^3>126\cdot256^3$. For $\nu=1$ the same comparison gives $2^h>126u^3$ at $n\ge256$. Smaller rows are covered by the bounded replay. The starting dyadic reduction gives $2^h>3u^3$.

## A positive polynomial bounds the two-adic column order

Set $t=v_2(j)=v_2(k)<h$, using the cubic dyadic reduction, and keep $v=u/\eta$ from the odd-cofactor argument. Thus $v$ is the odd mass of $n$ that divides both column coordinates, including a single three when it divides $j$. Consider

$$
Q=4H^2-2n(n-1)H+n(n-1)^2(n-2),\qquad
P=n^2H(n-2)Q .
$$

This degree-nine expression vanishes to order three at all five low-label points on rows one and two. The divisibility can also be read from the groups. First $Q_1^2\mid Q$, since $Q_1\mid H,n-1$. Then $A\mid Q$ because $A\mid H,n-2$. For the middle label, use the identity

$$
Q=n(n-2)\big((n-1)^2-H\big)-HD^2.
$$

Here $B\mid n-2,D$, and $(n-1)^2-H\equiv0\pmod B$. Hence $B^2\mid Q$. The factors $H$ and $n-2$ now supply the additional powers needed for $Q_1^3M^3\mid P$. The same product retains $L_0$ in $H$. At odd primes of $n$, $n^2$ supplies $u^2$, $H$ supplies $v^2W_0$, and $Q$ supplies $v$ since $v\mid n$ and $v^2\mid H$. Together the odd divisor is

$$
Q_1^3M^3 u^2v^3 W_0L_0\mid P.
$$

The discriminant of $Q$ as a quadratic in $H$ is $4n(n-1)^2(8-3n)<0$. Also $2H<n(n-1)$, so $0<Q<n(n-1)^2(n-2)$. With $H\le n^2/4$ this gives

$$
0<\frac{P}{Q_1^3M^3}<\frac{2\lambda^3 n^5}{(n-1)(n-2)}.
\tag{18}
$$

The three displayed terms of $Q$ have two-adic orders $4t+2$, $h+2t+1$ and $h+1$. If $4t+2\ge h+1$, then $P$ has order at least $3h+2t+2$. Comparing the resulting divisor with (18) yields

$$
2^{2t+2}\frac{v^3}{u}W_0L_0
<2\lambda^3\frac{n^2}{(n-1)(n-2)}<108.
$$

The bounded replay and $3u^3<2^h$ allow $h\ge16$, so in this branch $t\ge4$. Since $v^3/u\ge1/3$, the left-hand side is at least $1024/3$, a contradiction.

Thus $4t+2<h+1$. The first term has strictly smallest two-adic order, giving $v_2(P)=2h+6t+3$. Substituting in (18) proves

$$
\boxed{\;
2^{6t}u^2 W_0L_0
< \frac{(\lambda\eta)^3}{4}
  \frac{n^2}{(n-1)(n-2)}\,2^h .
\;}
\tag{19}
$$

In particular $2^{6t}u^3 W_0 L_0<7n$ for $n\ge256$, because $\lambda\eta\le3$ and $27\cdot256^2<28\cdot255\cdot254$. If $\nu=1$, the right-hand side strengthens to $n/3$ after multiplying by $u$.

The corresponding product for the shifted columns is

$$
P_1=n^2 H_1(n-2)K^2,\qquad K=2H_1+n(n-1).
$$

Now $Q_1\mid H_1,K$, and $A\mid K$ because $n\equiv2$ and $H_1\equiv-1\pmod A$. The middle group supplies $B^2W_1\mid H_1$, along with $B\mid n-2$. The row-one lifts in $H_1$ supply $L_1$. Also $\eta=3$ implies $3\mid H_1,K$, adding $\eta^3$ independently of the odd $u^2$ in $n^2$. Therefore

$$
Q_1^3M^3 u^2\eta^3 W_1 L_1\mid P_1,\qquad
0<\frac{P_1}{Q_1^3M^3}<\frac{9\lambda^3 n^6}{2(n-1)^3}.
$$

The bound uses $H_1\le(n-2)^2/4$ and $K<3n^2/2$. Let $s=v_2(H_1)$. If $s+1\ge h$, then $v_2(K)\ge h$ and hence $v_2(P_1)\ge4h+s+1$. The last display would give $2^{h+s+1}/u<243$, whereas $u<2^{h/3}$ and $h\ge16$ give $2^{h+s+1}/u>2^{5h/3}$. Thus $s+1<h$. The exact order is now $v_2(P_1)=2h+3s+3$, so

$$
\boxed{\;
2^{3s}\eta^3 W_1L_1
<\frac{9\lambda^3}{16}\left(\frac{n}{n-1}\right)^3 n
<16 n .
\;}
\tag{20}
$$

For odd $j$, the dyadic relation $j+k=n$ gives one of $j-1,k-1$ order one and the other order $s-1$. Thus (20) constrains odd columns that have a large shifted order. Together (19) and (20) leave the regime where the orders of both products are small.

### Bounds that retain the middle group

The separate factors in the two products give the following bounds before eliminating $B$. Here $v=u/\eta$ as above.

$$
\begin{aligned}
2^{2t}v^2 W_0L_0 &\le \frac{\lambda B n^2}{2(n-1)(n-2)},&
2^{4t}v B &<\frac{\lambda^2 n}{2},\\
2^s\eta B^2 W_1L_1 &\le\frac{\lambda(n-2)^2}{4(n-1)},&
2^s\eta &<\frac{3\lambda B n^2}{2(n-1)(n-2)}.
\end{aligned}
\tag{22}
$$

The four comparisons come respectively from $H,Q,H_1,K$. For $Q$ the divisor is $2^{4t+2}v Q_1^2MB$, and for $K$ it is $2^{s+1}\eta Q_1A$. These keep the actual size of $B$ in the bound. For example, $B$ of order $\sqrt n$ forces $4t\le\frac12\log_2 n+O(1)$ and bounded $s$. When $B$ is around $n^{1/3}$ and $u$ is bounded, the two bounds in each line meet at the exponents in (19) and (20).

### Effective finiteness near the two-adic thresholds

Put $G=2^{2t}$ and write $H=Q_1 A G r_0$ and $Q=4G^2Q_1^2MBw$, where $r_0,w$ are positive odd integers. Write $c=n/G^3=2^{h-6t}u$. The earlier $r<\lambda B/2$ and the strict upper bound on $Q$ give

$$
2G r_0<\lambda B,\qquad 2wG^2 B<\lambda^2 n,\qquad 4r_0w<\lambda^3 c .
\tag{23}
$$

Substitute $H=Q_1 M G r_0/B$ in the formula for $Q$ and cancel $(n-2)G^2$. The remaining equation is

$$
2w B^3-c\lambda^2 GB^2+c\lambda r_0G^2B-c r_0^2G^3=-2r_0^2.
\tag{24}
$$

For any upper bound on $h-6t$, (19) bounds $u$ as well. Then (23) bounds $h-6t$ below and leaves finitely many $c,\lambda,r_0,w$. Clearing denominators in (24) gives a fixed binary cubic in each case. Its dehomogenized polynomial becomes $aY^3-Y^2+Y-1$ after setting $B/G=r_0Y/\lambda$ and dividing by $cr_0^2$, where $a=2wr_0/(c\lambda^3)>0$. The discriminant $-27a^2+14a-3$ is negative. An irreducible form gives a Thue equation with effective integer solutions. A reducible form has one rational linear factor and a definite quadratic factor. Equating the linear factor to each divisor of the nonzero right side leaves finitely many quadratic equations. This is an effective finite reduction whenever $h-6t$ has a fixed upper bound, including varying $u$. [Magma Handbook on Thue equations](https://docs.magma-maths.org/v2.30-1/GlobalFields/NumberFieldsAndOrders/equation.html)

For the first dyadic levels set $u=1$ and $\delta=h-6t$. If $\lambda=1$, (23) excludes $\delta\le2$. At $\delta=3$ it gives $r_0=w=1$ and $2G<B<4G$. Equation (24) becomes

$$
B^3-4GB^2+4G^2 B-4G^3=-1.
$$

Reduction gives $4G\mid B^3+1$, so $4G\mid B+1$ because $B^2-B+1$ is odd. Hence $B=4G-1$. Substitution gives $4G(3G-2)(G-1)=0$, leaving only the small row $G=1$.

For $\lambda=3$, $h\equiv2,4\pmod6$ because $v_3(2^h-1)=1$. Thus $\delta\equiv2,4\pmod6$, and (23) excludes $\delta\le-4$. At $\delta=-2$, (23) gives $r_0=w=1$ and $2G/3<B<9G/8$. Equation (24) now reads

$$
8B^3-9GB^2+3G^2B-G^3=-8.
$$

The bounded replay allows $G\ge64$. Reduction modulo $G$ gives $B\equiv-1\pmod{G/8}$. Thus $B/G\le3/4$ or $B/G\ge55/64$. On $x>2/3$ the polynomial $8x^3-9x^2+3x-1$ is increasing, with value $-7/16$ at $3/4$ and positive value at $55/64$. Neither interval gives the required value $-8/G^3$.

For the next levels, run `magma verification/check-cubic-dyadic-boundary.m`. When $\lambda=3$, $n-1$ has three-adic order one, $H\equiv1\pmod3$, and both $r_0$ and $w$ are units modulo three. Under (23), Magma V2.30-1 checked 44 irreducible forms for $(\lambda,\delta)=(1,4),(1,5),(1,6),(3,2)$. The two reducible forms at $(1,4)$ factor as $(B-2G)(3B^2-2BG+4G^2)$ and $(B-6G)(B^2-2BG+12G^2)$. Their first factors are positive by (23), and the quadratic factors are positive, while their right sides are negative. The irreducible forms leave four rows, $n=4,16,32,64$, after the power-of-four, interval and $B\mid M$ tests. They are all already excluded. Consequently a dyadic cubic counterexample requires $h-6t\ge7$ if $\lambda=1$ and $h-6t\ge4$ if $\lambda=3$. [Exact Thue replay](../verification/check-cubic-dyadic-boundary.m)

The shifted product gives a second binary cubic. Put $T=2^s$ and write $H_1=TQ_1B^2 r_1$ and $K=2TQ_1Aw_1$. With $c_1=n/T^3$, the identity $K=2H_1+n(n-1)$ becomes

$$
2r_1 B^3+\lambda c_1 T^2 B-c_1 w_1 T^3=-2w_1,
\qquad
r_1w_1^2<\frac{9\lambda^3}{16}\left(\frac{n}{n-1}\right)^3 c_1.
\tag{25}
$$

Here $r_1,w_1$ are positive odd integers. The bound follows from the estimate on $P_1$ before its odd factors were dropped. The discriminant of the cubic in $B/T$ is negative because its leading and linear coefficients are positive and its quadratic coefficient is zero. With $u$ bounded and a fixed upper bound on $h-3s$, the same argument gives a finite list of fixed cubics. In the case $u=\lambda=1$, the product bound rules out $h-3s\le0$. At $h-3s=1$, it gives $r_1=w_1=1$, and the cubic gives $B^3+T^2B-T^3=-1$. Thus $T^2\mid B+1$, whereas the size of $H_1$ gives $B<T$.

For $u=\lambda=1$ the same replay checks the next four shifted levels $2\le h-3s\le5$. It verifies 17 irreducible forms and excludes the two reducible forms using their positive quadratic factors. There is no retained row after the power-of-two, $B\mid M$ and $H_1$ size tests. Hence $h-3s\ge6$ for this dyadic class. The combined Magma replay took 3.84 seconds of reported Magma time. [Exact Thue replay](../verification/check-cubic-dyadic-boundary.m)

### The first-order expansion of (24) repeats the product of (1)

*Status: algebraic identity, checked exactly. It closes queue lead A1 as nothing new.* During the queue review on 2 December a uniform lower bound for (24) was proposed. Put $q=2wr_0/(c\lambda^3)<1/2$ and $x_0=c\lambda^2/(2w)-r_0/\lambda$. Expanding (24) around $x_0$, which is close to its real root, gives the integer
$$
N=2w\lambda B-G(c\lambda^3-2wr_0)
$$
and the estimate $0<N\le8(wr_0)^3G/(c^2\lambda^6(1-3q+3q^2))$. $N\ge1$ would then give $(wr_0)^3\ge c^2\lambda^6/(32G)$, uniformly in the gap $h-6t$. The estimate is correct. A search for integer solutions of (24) and (23) found 162 of them, with $G\le64$, $r_0\le59$ and $n/G^2\le4000$ for both values of $\lambda$. All have $N>0$, the largest ratio to the bound is $0.592$, and $v_2(N)=1$ whenever $n/G^2$ is even. This was a scratch run.

The bound contains nothing new, because $N$ is an explicit function of the column. Substitute $w=Q/(4G^2Q_1^2MB)$, $r_0=HB/(Q_1MG)$ and $\lambda Q_1=n-1$. Then $B$ cancels and
$$
4G^2Q_1^3M^2\,N=Q\big((n-1)(n-2)+2H\big)-n(n-1)^3(n-2)^2=8H^2(H-n+1)=8H^2H_1 .
$$
The middle identity holds for polynomials in independent $n,H$. The terms of degrees zero and one in $H$ cancel exactly. Hence
$$
N=\frac{2H^2H_1}{G^2Q_1^3M^2}.
\tag{27}
$$
Positivity is immediate. $N$ is an integer because $Q_1AG\mid H$ and $Q_1B^2\mid H_1$. The bound $N\ge1$ is the product of the two divisibilities in (1), with $g^4$ replaced by its two-part $G^2$. So the lead is strictly weaker than (9), which also retains $u,T,W_0,W_1,L$. Similarly, $q=2QH/(n(n-1)^3(n-2)^2)$ depends only on $(n,j)$. The lower bound on $wr_0$ is therefore the lower bound $j^3\gtrsim g^4n^2/\lambda^3$, which (1) already gives through $H\ge g^2Q_1A$ and $H_1\ge Q_1B^2$.

The same substitution links the two cubics. Since $K=2H+(n-1)(n-2)$,
$$
Tw_1=\lambda B+Gr_0 .
\tag{28}
$$
For even $j$, $H_1$ is odd, so $T=1$ and (25) is at its trivial level $s=0$. For odd $j$, $G=1$ and (24) has gap $h$. The two near-threshold families are therefore disjoint by the parity of $j$, and each sector carries only one of the cubics (24), (25).

**Obstruction for later work.** The rational point $x_0$ approximates the root of (24) to first order in $q$. Its integrality is exactly the divisibility of $H^2H_1$. A second-order point $Y=1/q-1+q^2$, with $Y=\lambda B/(Gr_0)$, has denominator divisible by $c^2\lambda^6$. A Liouville comparison then gives only $16Gr_0(wr_0)^4\gtrsim c\lambda^3$, which is trivial. Control that is uniform in the gap needs either a divisibility for $w$ or $r_0$ beyond (1), or an approximation bound for the root of $aY^3-Y^2+Y-1$ that is effective uniformly in $a$, as in Thue–Siegel. [Exact identity check](../verification/check-cubic-quotients.mjs)

### The unshifted monomial threshold at every degree

Give $n$ weight six and $j$ weight one, and let $w(F)$ be the minimum weight of a nonzero monomial of a bivariate polynomial $F$. Put $m_{r,s}=\operatorname{mult}_{(r,s)}F$. Then every nonzero $F$ satisfies

$$
w(F)+3(m_{1,0}+m_{1,1})+
 2(m_{2,0}+m_{2,1}+m_{2,2})\le6\deg F.
\tag{21}
$$

Use the three curves $j=0$, $n-j=0$ and $Q=0$. The last is irreducible even over $\mathbb C$ because

$$
4Q=D^4-2nD^2+n(n-2)^2(3n-2)
$$

is Eisenstein at $n$ over $\mathbb C[n]$. At $(0,0)$ the curve $Q=0$ is smooth, with $n$ of order four in the local parameter $j$, since $\partial Q/\partial n=-2$ there and $Q(0,j)=4j^4$. At the five numbered points the multiplicities of $Q$ are $(2,2,1,2,1)$, in row order. For row one the quadratic terms in $n-1,H$ are $4H^2-2(n-1)H-(n-1)^2$. For the outer row-two points the linear part in $n-2,H$ is $2(n-2)-4H$. At the middle point the alternative expression for $Q$ gives quadratic part $2(n-2)^2-D^2$.

Assume first that none of the three curves divides $F$. The restriction of $F$ to either line has order at least $w(F)/6$ at the origin. On $Q=0$ every monomial $n^a j^b$ has order $4a+b\ge(2/3)(6a+b)$, so the restriction there has order at least $2w(F)/3$. These contributions add to $w(F)$. At the five other points, the ordinary lower bound on local intersection multiplicity is the product of the two curve multiplicities. Summing over the three curves gives the coefficients $3,3,2,2,2$ in (21). Bézout bounds the sum by $6\deg F$.

Each removable factor $j,n-j,Q$ satisfies (21) with equality. The lines have degree one and weight one, and $Q$ has degree four and weight four. Monomial weight and local multiplicities add under products. Factoring these three curves out therefore proves (21) for all $F$.

**The sextic $R$ is another equality case** (queue task Q2, 5 December 2026). At index four the [sextic](quartic-row-three.md#proposition-4-a-two-adic-sextic)

$$
R=-12H^3+6n(n-1)H^2-3n(n-1)^2(n-2)H+n(n-1)^3(n-2)^2,\qquad R(0,j)=12j^6,
$$

proves a new two-adic bound. Here it has multiplicities $(3,3,2,2,2)$ at the five points, and $w(R)=6$ from the monomials $12j^6$ and $-4n$. So $6+3\cdot6+2\cdot6=6\deg R$, and $R$ meets (21) with equality, like $j$, $n-j$ and $Q$.

Its own bound, $2^{\min(6t,h)}g_o<\lambda^3n$, from $R<n(n-1)^3(n-2)^2=4\lambda^3nQ_1^3M^2$, is weaker than (19). In exponents it reads $6\tau+\mu<1$ against $6\tau+3\mu<1$, and it also loses $W_0L_0$. Its multiplicity is the same at the three row-two points, so it cannot keep $B$ as (22) does. The products $HQR$ and $H^2H_1R$ multiply these bounds and improve neither (19) nor (20). At index four the gain came only from the row-three points $(3,1),(3,2)$, which do not exist here. *Status: algebraic comparison. The weight and multiplicities are checked in the [row-three checker](../verification/check-quartic-row-three.mjs).*

In particular, degree at most $3d$ and multiplicity at least $d$ at all five points force $w(F)\le6d$. If $t/h\le1/6$, at least one monomial has order at most $dh$ from its powers of $n,j$. Thus the five-point method cannot obtain a strict power saving in this range from the monomial orders alone. The bound applies with different uniform multiplicities on the two rows, since the deductions in (21) are six times the sum of those multiplicities. More generally, at the balanced size profile with both row-one groups of order $n^{1/2}$ and all row-two groups of order $n^{1/3}$, (21) bounds the weighted contribution for arbitrary multiplicities. Extra cancellation or a size inequality stronger than this profile remains available.

### A rational family of relaxed columns with middle group $n^{1/3}$

*Status: algebraic proof for the family and its row-zero obstruction. Bounded experiment for its dyadic members. This completes queue item B1, 5 December 2026, through its second checkpoint.* Rows one and two alone admit the middle size $B\sim n^{1/3}$ on an explicit rational curve. For an integer $y$ put

$$
n=\frac{2y^3-9y^2+9y+4}{2},\qquad j=\frac{(y-2)(y+1)(2y-3)}{6},\qquad k=n-j .
\tag{29}
$$

All nine shifted values factor:

| Value | Factorization | Value | Factorization |
| --- | --- | --- | --- |
| $2(n-1)$ | $(y-2)(2y^2-5y-1)$ | $2(n-2)$ | $y(y-3)(2y-3)$ |
| $6j$ | $(y-2)(y+1)(2y-3)$ | $3k$ | $(y-3)(2y^2-5y-1)$ |
| $6(j-1)$ | $y(2y^2-5y-1)$ | $3(k-1)$ | $y(y-2)(2y-7)$ |
| $6(j-2)$ | $(y-3)(2y^2+y+2)$ | $3(k-2)$ | $(2y-3)(y^2-4y+1)$ |

**Claim.** For $y\equiv8\pmod9$ and $y\ge8$, $n$ and $j$ are integers with $4\le j<n/2$. The column passes every low-label test on rows one and two at primes $p\ge5$. The only power of three on these rows is $9\Vert n-1$. It is active, and $j\equiv0\pmod9$. For odd $y$ the middle group is exactly $B=y$. Up to powers of two and three, the other groups are $U\asymp y$, $V\asymp y^2$ and $C_0,C_2\asymp y$. So the exponents tend to $(\upsilon,\nu',\gamma_0,\beta,\gamma_2)=(1/3,2/3,1/3,1/3,1/3)$, with row two exactly balanced.

*Proof.* Let $p\ge5$ and $p^e\Vert n-1$. The factor $y-2$ divides $6j$, and $2y^2-5y-1$ divides $6(j-1)$. A prime dividing both would divide $6$. So $p^e$ divides one of them, hence $j$ or $j-1$. On row two, $2y-3$, $y$ and $y-3$ divide $6j$, $6(j-1)$ and $6(j-2)$. Their pairwise gcds divide $3$, so each $p^e\Vert n-2$ goes to one label. At $y\equiv8\pmod9$, $y-2$ and $2y^2-5y-1$ are $6\bmod9$, and $9\mid y+1$. Thus $9\Vert n-1$ and $27\mid6j$. The factors of $2(n-2)$ and $2n\equiv2\pmod9$ are prime to three. Finally $n/2-j=y(2y^2-17y+29)/12>0$ for $y\ge7$. $\square$

In the curve picture of (21), (29) is a rational cubic that meets the lines $n=1$ and $n=2$ only at the five low-label points. It meets $n=1$ once at $(1,0)$ and twice at $(1,1)$, and $n=2$ once at each of $(2,0),(2,1),(2,2)$, at $y=3/2,0,3$.

**Consequences.**

1. *The four bounds admit a realizable relaxed profile.* Every relation that follows from rows one and two holds on the family. Examples are the four column factorizations of B2 and the identities behind (22)–(28). The four lines of (22), evaluated with $v=W_0=L_0=W_1=L_1=1$, hold for 10,801 of the 11,111 members with $y\le10^5$. So no relation among $U,V,C_0,B,C_2$ built only from rows one and two and sizes can exclude $\beta=1/3$.
2. *The two-adic order of $n$ does not exclude it either.* The polynomial $2n(y)$ vanishes modulo two at both residues and has odd derivative $6y^2-18y+9$. So it has two simple two-adic roots, and $v_2(2n(y))$ is unbounded on each class $y\equiv8\pmod9$.
3. *Row zero excludes it.* The identity
   $$(2y^2+y-2)\cdot2n+(-2y^2+3y+4)\cdot6j=16$$
   gives $\gcd(n,j)\mid16$. The active row-zero labels need $u/\eta\mid j$, so $u=\eta$. Since $3\nmid n$ on the class, $n=2^h$. Then $2y^3-9y^2+9y+4=2^{h+1}$ is a Thue–Mahler equation with effectively finitely many solutions. The checker finds no member through $h\le4000$. The only solutions of $2n(y)=2^{h+1}c$ with $c\in\{1,3\}$ there are $y=0,3,4$, with $n=2,2,12$. *All heights: unresolved here. They need a Thue–Mahler solve.*

So B1 has its answer. Excluding the middle sector at $n^{1/3}$ must use row zero, either $u/\eta\mid j$ or $3u^3<2^h$, beyond the orders $t,s$. For a general column this is the CRT coincidence between $j\bmod Q_1M$ and $j\equiv0\bmod u/\eta$. The family shows where that input is needed. It also shows that relaxing row zero is too weak.

**The balanced sextic.** A sextic curve with pattern $(3,3)$ on $n=1$ and $(2,2,2)$ on $n=2$ would realize the fully balanced profile, with $U\sim V\sim n^{1/2}$. Write $j=UC_0a=VBb+1=C_2\gamma+2$ and $n-1=LUV$, $n-2=LC_0BC_2$, with monic groups. The scratch search for relaxed columns through $n\le10^8$ found only members of (29) near the balanced profile. [Proposition 10](#excluding-every-rational-balanced-sextic) now rules out the rational sextic.

#### Reduction to the two row-one cubics

Let $U,V$ be coprime monic cubics and $L\ne0$, and put $n=1+LUV$. The row-one labels determine a unique $J_0$ of degree below six by $J_0\equiv0\pmod U$ and $J_0\equiv1\pmod V$. Explicitly, $J_0=U(U^{-1}\bmod V)$ with the inverse reduced to degree below three. Every column polynomial of degree at most six satisfying the row-one labels has the form $J=J_0+aUV$ for a constant $a$.

In the six-dimensional algebra $A=\mathbb Q[x]/(UV-1/L)$, let $\operatorname{tr}$ be the trace of multiplication. Since $UV=1/L$ in $A$, the row-two labels force $\overline J=\overline J_0+s$, where $s=a/L$. For the balanced pattern the three eigenvalues $0,1,2$ have multiplicity two, so $\operatorname{tr}(\overline J)=6$ and

$$
s=1-\frac{\operatorname{tr}(\overline J_0)}6.
$$

It remains to solve two conditions on $U,V,L$: $\overline J(\overline J-1)(\overline J-2)=0$ in $A$, and $\operatorname{tr}(\overline J^2)=10$. These conditions also suffice for the required polynomial factors. The cubic identity makes multiplication by $\overline J$ diagonalizable over $\mathbb Q$. If its eigenspace dimensions are $m_0,m_1,m_2$, the dimension and two traces give $m_0+m_1+m_2=6$, $m_1+2m_2=6$ and $m_1+4m_2=10$. Thus each dimension is two. On the factor of $UV-1/L$ belonging to an eigenvalue $r$, $J-r$ vanishes modulo the entire factor, with its multiplicities. Equivalently, that eigenspace is the kernel of multiplication by $J-r$, of dimension $\deg\gcd(UV-1/L,J-r)$. The three gcds therefore recover $C_0,B,C_2$ as monic quadratics, including when a quadratic has a repeated root.

The system has seven unknowns before affine normalization, the six coefficients of $U,V$ and $L$. The cubic identity gives six polynomial remainder equations after clearing denominators, and the second trace gives one more. The relevant locus has $L\ne0$ and $\gcd(U,V)=1$. [Proposition 10](#excluding-every-rational-balanced-sextic) eliminates that locus over $\mathbb Q$ using the factor degrees.

#### Excluding the centred symmetric sextic

**Proposition 9.** The balanced sextic system over $\mathbb Q$ has no solution with $V(x)=-U(-x)$ after a rational translation.

Write $U=x(x^2+b)+(a x^2+c)$ and $V=x(x^2+b)-(a x^2+c)$, with $c\ne0$ by coprimality. Put $t=x^2$, $A(t)=t+b$, $E(t)=at+c$ and $P(t)=tA(t)^2-E(t)^2$. Then $n=1+LP(t)$. The row-one interpolant satisfies $J_0(-x)=1-J_0(x)$ by uniqueness. Its multiplication trace in the quotient by the even polynomial $P(x^2)-1/L$ is three, since reflection preserves trace. Thus the trace formula gives $J=J_0+LUV/2$, and $D=2J-n=xF(t)$ for $\deg F\le2$. On the factors $U,V$, $D$ equals $-1,1$ respectively. It follows that $EF-A=kP$ for a constant $k$.

The middle degree-two factor of $n-2$ is the monic $\gcd(n-2,D)$. It is even and has the form $x^2-s$ with $s\in\mathbb Q$. Hence $F(s)=0$, $LP(s)=1$ and $P(t)-P(s)=(t-s)R(t)$ for a monic quadratic $R$. Write $F=(t-s)K(t)$. Substituting at $s$ gives $kP(s)=-A(s)$, and dividing the original identity by $t-s$ gives $EK-1=kR$. The two outer label factors require $R\mid t(t-s)^2 K^2-4$. Consequently

$$
R\mid t(t-s)^2-4E(t)^2.
$$

If $a=0$, then $F=A/c$ and $s=-b$. In that case $P(t)-P(s)=t(t+b)^2$, so $D^2$ vanishes modulo $n-2$. The row-two cubic identity $D(D^2-4)=0$ modulo $n-2$ forces $D=0$ there. This is impossible for the nonzero polynomial $D=x(x^2+b)/c$ of degree three.

For $a\ne0$, replace $x$ by $a x$ and renormalize the monic factors to get $a=1$. The excluded common factor $A=E$ gives $b\ne c$. At $t=-c$, $EK-1=kR$ gives $P(s)=(s+b)R(-c)$. With $u=b+s$ and

$$
R=t^2+(2b+s-1)t+b^2-2c+(2b-1)s+s^2,
$$

this identity reduces to $u^2-c(u+1)-s=0$ after removing the factor $c-b$. The coefficient of $t$ in the remainder of $t(t-s)^2-4(t+c)^2$ modulo $R$ gives $6c=3u^2+4u-3s-3$. The constant coefficient, after this substitution, is minus one ninth of

$$
9s^2+(-18u^2-12u+9)s+9u^4+24u^3+22u^2-6u-18.
$$

The first identity for $u$ now gives $3(u-1)s=3u^3+u^2+u-3$. At $u=1$ the right side is two, so $u\ne1$. Substituting for $s$ in the constant equation and multiplying by $9(u-1)^2$ gives $9u^2(4u-3)(3u^2+4u-3)=0$. The quadratic has nonsquare discriminant $52$. Thus $u$ is zero or $3/4$. The corresponding $(b,c,s)$ are $(-1,-1,1)$ and $(3/16,0,9/16)$, both excluded by coprimality. This settles the centred symmetric case. The asymmetric sextic and the original counterexample problem remain open. $\square$

**Replay.** `node verification/check-cubic-middle-family.mjs 100000 4000` runs in under a second. It proves the nine factorizations and the Bézout identity exactly, by evaluation at 41 points above the degrees. It checks the three-adic class. For each of the 11,111 members it factors $n-1,n-2$ directly and tests every low label, confirms $B$ is the odd part of $y$, and evaluates (22). It finds the dyadic members through $h\le4000$ from the two two-adic roots. A planted label error at $y=98$ makes it fail. [Family checker](../verification/check-cubic-middle-family.mjs)

#### When the row-one cubics have the same quadratic coefficient

Write $T=1/L\ne0$ and let $W=(U+V)/2$. If $V-U=2\delta$ is constant, coprimality gives $\delta\ne0$, and $J_0=-U/(2\delta)$. The algebra $\mathbb Q[x]/(W^2-\delta^2-T)$ is free of rank three over $\mathbb Q[W]/(W^2-\delta^2-T)$ with basis $1,x,x^2$, by monicity of $W$. Therefore multiplication by $W$ has trace zero, even when the quadratic has a double root. The trace formula gives $J=J_0+LUV/2$, so $D=2J-n=-W/\delta$. Its square in the row-two algebra is constant, which rules out the simultaneous eigenvalues $-2,0,2$ required of $D$.

If $V-U$ has degree one, translate its rational zero to the origin and write $U=W-\delta x$, $V=W+\delta x$, $W=x^3+a x^2+b x+c$. Here $\delta c\ne0$ by the degree of the difference and coprimality. The row-one interpolant satisfies

$$
J_0=\frac{U(x^2+ax+b+\delta)}{2\delta c},\qquad
2\delta xJ_0=UV/c-W+\delta x.
$$

Indeed $x(x^2+ax+b+\delta)\equiv-c\pmod V$ and $U\equiv-2\delta x\pmod V$. In the row-two algebra $UV=T$. If $s$ is the constant shift of $J_0$ there, set $q=\delta(2s-1)$ and $A_0=T/c$. Then

$$
\delta xD=A_0-W+qx,\qquad W^2=\delta^2x^2+T.
$$

On the row-two factor for label $D=r$, where $r\in\{-2,0,2\}$, the corresponding monic quadratic is a scalar multiple of

$$
Q_r(x)=\big((q-\delta r)^2-\delta^2\big)x^2+2A_0(q-\delta r)x+A_0^2-T.
$$

Each leading coefficient is nonzero: its vanishing would make $q-\delta r=\pm\delta$ and leave a nonzero linear term. Their common constant term must also be nonzero, since the three label factors are pairwise coprime. Thus $c^2\ne T$, and the product of the three normalized $Q_r$ equals $W^2-\delta^2x^2-T$. Comparing constant terms and the ratios of the linear to constant coefficients gives

$$
(q^2-\delta^2)^2(9\delta^2-q^2)=T\left(\frac{T(c^2-T)}{c^3}\right)^2,
\qquad b=-3q.
$$

In the linear-difference case put $y=\delta x/c$, $z=q/\delta$, $\lambda=T/c^2$, and write $W/c=A y^3+B y^2-3zy+1$. The conditions above give $\lambda\notin\{0,1\}$. The normalized product identity, before making the quadratics monic, is

$$
\prod_{r\in\{-2,0,2\}}
\bigl(((z-r)^2-1)y^2+2\lambda(z-r)y+\lambda(\lambda-1)\bigr)
+\lambda^3(\lambda-1)^2\bigl((A y^3+B y^2-3zy+1)^2-y^2-\lambda\bigr)=0.
$$

The coefficients of $y^2,y^3$ determine $B,A$ linearly in that order. Their solutions have denominators dividing $2\lambda(\lambda-1)$ and $2\lambda(\lambda-1)^2$, respectively. Substitute them in the coefficients of $y^4,y^5,y^6$. A Gröbner basis computation over $\mathbb Q$ shows that the ideal generated by the resulting three numerators contains $\lambda(z^2-1)$. Thus $z=\pm1$, which makes the middle quadratic lose its leading coefficient. This contradiction proves that the balanced sextic requires $\deg(V-U)=2$. The remaining branch can be normalized over $\mathbb Q$ to $U=x^3+px+q$ and $V=x^3+x^2+rx+s$ by translation and rescaling.

Run `python verification/check-cubic-linear-difference.py` with SymPy to verify the coefficient identities and the ideal membership. This calculation uses the constant term of the product identity to fix its scalar factor, so it remains valid at repeated roots of an individual label factor.

#### Excluding every rational balanced sextic

**Proposition 10.** Let $U,V\in\mathbb Q[x]$ be coprime monic cubics and let $T\in\mathbb Q^\times$. No $J\in\mathbb Q[x]$ of degree at most six has labels $0,1$ on $U,V$, respectively, and labels $0,1,2$ on three monic quadratic factors whose product is $UV-T$. A label $a$ on a factor $P$ means $P\mid J-a$.

**Proof.** Write $J_0$ for the degree-below-six row-one interpolant. The multiplication trace of $J_0$ in $\mathbb Q[x]/(UV)$ is three by the Chinese remainder theorem. The trace of each power of $x$ through degree five is unchanged in $\mathbb Q[x]/(UV-T)$, by the Newton identities since only the constant coefficient changes. Thus the trace there is still three, and the balanced multiplicities fix $J=J_0+1/2$ modulo $UV-T$.

Initially write $J_0=US$ and $J_0-1=VW$ with $\deg S,\deg W\le2$. Put $B$ equal to the label-one factor and $A$ equal to the product of the other two. They are coprime because the labels differ. Modulo $UV-T$ we have $TSW=J_0(J_0-1)$. The label congruences imply $A\mid SW-3/(4T)$ and $B\mid SW+1/(4T)$. The first polynomial cannot vanish identically, since then the second would be the nonzero constant $1/T$. Hence $\deg SW=4$. The leading coefficients of $S,W$ are equal by $US-VW=1$. Divide both by their common leading coefficient to make them monic and denote the rescaled right-hand side of $US-VW$ by $\delta\ne0$. With $K=SW$ and $C=3\delta^2/(4T)$ the two conditions are now

$$
A=K-C,\qquad B\mid K+C/3,\qquad AB=UV-T.
$$

Divide $U$ by $W$ and $V$ by $S$. The two linear quotients have the same constant $k$, since a difference would contribute a term of degree four to $US-VW=\delta$ that the linear remainders cannot cancel. If $S=W$, their common quadratic would divide $\delta$. If $S-W$ is a nonzero constant, the two remainders are the same constant $h=\delta/(S-W)$. Indeed, writing the remainders as $R,R'$, the term $(R-R')W$ has degree at least two unless $R=R'$, and $R(S-W)$ has degree at most one. Now $UV-T$ reduces modulo $K-C$ to $C(x+k)^2+h(x+k)(S+W)+h^2-T$. This cubic has leading coefficient $2h\ne0$, contradicting $A\mid UV-T$.

In the remaining case $S-W$ is linear. Translating its root to zero and rescaling $x$ by its slope, then renormalizing all factors to be monic, makes $S-W=x$. The equations retain their form with the correspondingly rescaled $T,\delta$. Write

$$
S=x^2+(b+1)x+c,\qquad W=x^2+bx+c.
$$

Here $c\ne0$ by $US-VW=\delta$. Comparing the coefficients of the linear remainders in that identity gives

$$
U=(x+k)W+h(x+b),\qquad V=(x+k)S+h(x+b+1),\qquad h=-\delta/c\ne0.
$$

Set $m=2b+1$, $e=b(b+1)$ and $D=x^2+mx+e$. Then $K=x^2D+cx(2x+m)+c^2$ and

$$
UV-T=(x+k)^2(K-C)+C(x+k)^2+h(x+k)(2xD+c(2x+m))+h^2D-T.
$$

For $K-C$ to divide $UV-T$, the last four terms must equal $2h(K-C)$ by their degree and leading coefficient. Comparing $x^3,x^2,x,1$, in that order, yields

$$
k=0,\qquad C=2hc-h^2,\qquad m(h-c)=0,\qquad h^2e-T=2h(c^2-C).
$$

The middle factor is now $B=x^2+2h$. The coefficient of $x$ in $K+C/3$ modulo $B$ is $m(c-2h)$. Along with $m(h-c)=0$ and $h\ne0$, this forces $m=0$ and $e=-1/4$. In particular $V(x)=-U(-x)$ in these coordinates.

For a direct rational obstruction, put $z=c/h$ and $D_0=6z^2-20z+22$. The constant term of $K+C/3$ modulo $B$ gives $hD_0=-3$. The outer constant equation gives $T/h^2=-1/4-2h(z-1)^2$, while $4TC=3h^2c^2$ gives $T/h^2=3z^2/[4(2z-1)]$. Here $D_0$ and $2z-1$ are nonzero by $hD_0=-3$ and $C\ne0$. Equating and clearing denominators yields

$$
(3z-1)(z+1)D_0-24(2z-1)(z-1)^2=2(3z^2-8z+1)^2=0.
$$

The quadratic has nonsquare discriminant $52$. This contradiction proves the proposition, including when a single label factor has a repeated root. The result excludes the specified polynomial profile. The existence of a counterexample at $i=3$ remains open. $\square$

### Bounded $bd$ and bounded $H/(Q_1A)$

*Status: algebraic proof of effective finiteness for each fixed pair, bounded search for the points. Queue item B2, first session, 5 December 2026.* Put

$$
e=\frac{H_1}{Q_1B^2}=bd,\qquad r=\frac{H}{Q_1A},\qquad Y=\frac{D}{2B}.
$$

These are positive integers by (1), and $Y$ is an integer because $B$ is odd and divides $D=(k-1)-(j-1)$. Substituting $H=Q_1Ar$, $H_1=Q_1B^2e$, $\lambda Q_1=n-1$ and $2AB=n-2$ into $D^2=n^2-4H$ gives

$$
\lambda(eB^2+\lambda)^2-er(2eB^3+2\lambda B+r)=\lambda r^2Y^2,\qquad n-2=\frac{2B(eB^2+\lambda)}{r}.
\tag{30}
$$

Thus $W=\lambda rY$ satisfies $W^2=\lambda P(B)$ with

$$
P(B)=\lambda e^2B^4-2e^2rB^3+2\lambda^2eB^2-2\lambda erB+\lambda^3-er^2,\qquad
\operatorname{disc}P=-16e^9r^6(27er^2-16\lambda^3).
$$

**Proposition 6.** For each fixed $(e,r)$ there are only finitely many bad cubic columns, with an effective bound, whatever $h$ and $u$.

*Proof.* If $27er^2\ne16\lambda^3$, then $P$ has four distinct roots. The column then gives an integral point on a genus-one quartic model. Baker's method bounds such points effectively, and (30) recovers $n$ from $B$. Equality needs $\lambda=3$ and $er^2=16$, that is $(e,r)\in\{(16,1),(4,2),(1,4)\}$. There $3P=3(cB-1)^2q(B)$ with $c=4,2,1$, and $3q(B)=(3cB-1)^2+32$. So $X^2-(3cB-1)^2=32$, whose only solution with $B\ge1$ is $B=1$. This is excluded by $C_1\ge23$. $\square$

Bounded pairs control the earlier quantities. The strengthened divisibilities give $r\ge g^2W_0L_0\ge4^t(u/\eta)^2W_0L_0$ and $e\ge2^sW_1L_1$. So a bounded pair bounds $t$, $s$ and $u$, but not $h$, and Proposition 6 needs no dyadic input. Unlike (24) and (25), it does not need the gaps $h-6t$ or $h-3s$ to be bounded. The integral points themselves are not computed here. That needs a quartic integral-point routine such as Magma's.

**Bounded search.** With $1\le e,r\le60$, odd $3\le B\le2\cdot10^5$ and $4\mid n$, the integral points of (30) give only $n=496$, $9{,}892$, $175{,}492$ and $335{,}548$. None is a dyadic row with $3u^3<2^h$. The last is the member $y=71$ of family (29), at $(e,r)=(15,32)$.

Without the parity conditions a Pell sequence appears at $\lambda=e=1$: $B=2,12,70,\ldots$ and $r=1,5,29,\ldots$, with $n=22,698,23662,\ldots$. Every member has $B$ even, so none is a column. The sequence shows that bounded $e$ alone gives no finiteness from (30): $r$ must be controlled too.

**What remains of B2.** The sector with $e$ bounded and $r$ growing, up to $r<\lambda B/2$. Here $Z=\lambda(eB^2+\lambda)/r-eB$ satisfies

$$
Z^2=e^2B^2+\lambda^2Y^2+\lambda e,\qquad n-2=\frac{2B(Z+eB)}{\lambda}.
$$

So the columns are integral points on a fixed conic surface for each $e$. Row zero has to enter through $n=2^hu$, as B1 predicts.

**Replay.** `node verification/check-cubic-bounded-bd.mjs` takes 5 seconds. It checks (30), the formula for $n-2$ and the conic at 4,000 rational points, and the discriminant formula at 400 integer triples. It checks the three degenerate factorizations, and runs the point search with $e,r\le40$ and $B\le5\cdot10^4$. The wider search above is the same code run with arguments `60 200000`. [Checker](../verification/check-cubic-bounded-bd.mjs)

**Session two: the divisor form.** *Status: algebraic identities, a heuristic count and a bounded search. Queue item B2, second session, 5 December 2026. The branch remains open, and B2 is parked under its stop rule.* Put $a'=(j-1)/B$ and $d'=(k-1)/B$, which are integers, and

$$
\alpha=\lambda a'-eB,\qquad \delta=\lambda d'-eB.
$$

Then $(j-1)(k-1)=Q_1B^2e$ and $j+k=n=2AB+2$ give

$$
\alpha\delta=e(eB^2+\lambda),\qquad \alpha+\delta+2eB=2\lambda A,\qquad r=\frac{2\lambda\alpha\delta}{e(\alpha+\delta+2eB)}.
\tag{31}
$$

Both $\alpha$ and $\delta$ are positive. Order them so that $\alpha\le\delta$. Then $\delta>\sqrt{e(eB^2+\lambda)}>eB$, so $\alpha+\delta+2eB<4\delta$, and

$$
\frac{\lambda\alpha}{2e}<r\le\frac{2\lambda\alpha}{e}.
$$

So $r$ is bounded exactly when the smaller factor $\alpha$ is. For bounded $e$ that case is Proposition 6. What is left of the bounded-$bd$ sector is the case of an intermediate divisor: $\alpha\to\infty$ while $\alpha\le\sqrt{e(eB^2+\lambda)}$ divides $e(eB^2+\lambda)$. Eliminating $\delta$ and $A$ with $n=2^hu$ gives, for each fixed $e$,

$$
B(eB+\alpha)^2+\lambda(eB+2\alpha)=\lambda\alpha\,2^hu.
$$

This is one exponential equation on a surface in $(B,\alpha)$. It is not homogeneous in $(B,\alpha)$, so it is not a Thue–Mahler equation. No curve inside the surface is forced by rows one and two, because every divisor $\alpha$ of $e(eB^2+\lambda)$ gives a relaxed column. So neither checkpoint of B2 is reached: no explicit $X$ and no named Thue–Mahler equations.

A heuristic count supports finiteness but proves nothing. For a row near $N$, (31) gives $n\approx eB^3/\alpha$ with $\alpha\lesssim eB$, so $N^{1/3}\lesssim B\lesssim N^{1/2}$. There are about $N^{1/2+o(1)}$ pairs $(B,\alpha)$ with $n$ near $N$, while dyadic rows with $3u^3<2^h$ have density about $N^{-3/4}$. The expected number of columns near $N$ is therefore $N^{-1/4+o(1)}$, which sums over dyadic scales.

**Dyadic search.** All dyadic rows $n=2^hu$ with $16\le h\le52$, odd $u\le499$ and $3u^3<2^h$ were tested, 7,031 rows. For each unitary divisor $B\ge23$ of $M$ and each allowed $\lambda$, the script takes every $e\le10^5$ with $e\equiv-\lambda B^{-2}\bmod A$, which is forced by $rA=eB^2+\lambda$. It then tests whether $A^2-eQ_1=Y^2$ is a square. There were 38,399 divisor candidates and no square. The branches $B=7,15$ are excluded at all heights below. *Bounded experiment; necessary conditions only.*

**Replay.** `py verification/check-cubic-bounded-bd-dyadic.py` takes about 30 seconds with sympy. `node verification/check-cubic-bounded-bd.mjs` now also checks (31) at its 4,000 rational points. [Dyadic search](../verification/check-cubic-bounded-bd-dyadic.py)

## Small groups by exact periodic tests

The outer-group equations in the earlier [bounded-group theorem](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/cubic_residue_groups.md) take the following form. Put $C=C_0,x=k$, or $C=C_2,x=j$. Then

$$
\lambda C x(x-1)=\ell(n-1)(n-2),\qquad \ell\in\mathbb Z_{>0}.
\tag{3}
$$

Here $x\equiv2\bmod C$; the other groups of $M$ divide $x$ or $x-1$. Also $Q_1\mid x(x-1)$, and $x(x-1)$ is even. This gives integrality in (3). For $C_0$, $\lambda C/4<\ell<\lambda C$, by $n/2<x\le n-4$. For $C_2$, $\ell<\lambda C/4$, by $x\le n/2-1$.

Write $v$ for the active odd part of $u$. Then $v\mid\ell$ since $v\mid x$ and is coprime to the right-hand row factors. The only possible omitted component is a single three, so $u=v$ or $u=3v$. Reducing (3) after dividing by $C$ gives

$$
\gcd(\ell,C)=1,\qquad 2^{h-1}u\equiv1+C\lambda\ell^{-1}\pmod{C^2}.
\tag{4}
$$

If $\lambda=3$, divide the factor three in (3) and reduce modulo three. Because $x\equiv2\bmod3$, this gives $\gcd(\ell,3)=1$ and $2^h u\equiv1+3C\ell^{-1}\bmod9$. Also $3\nmid u$ if $\lambda=3$ or $3\mid C$. Finally $Y=2x-1$ gives the square test

$$
Y^2=1+\frac{4\ell(n-1)(n-2)}{\lambda C}.
\tag{5}
$$

For the middle group write $\kappa=Ar$. From $B^2\mid\kappa-\lambda$ one gets $\gcd(r,\lambda B)=1$ and

$$
2^{h-1}u\equiv1+B\lambda r^{-1}\pmod{B^3},\qquad
D^2=n^2-\frac{2r(n-1)(n-2)}{\lambda B}.
\tag{6}
$$

Also $v^2\mid r$. If $\lambda=3$, use $H=((n-1)/3)Ar\equiv1\bmod3$ and $AB\equiv1\bmod3$ to obtain $2^h u\equiv1+3Br^{-1}\bmod9$. For $B\le21$ and $n\ge256$, $H\le n^2/4$ gives $r\le\lambda Bn^2/(2(n-1)(n-2))<(\lambda B+1)/2$, hence $r<\lambda B/2$. Write $r=2^{2t}r_0$ with $r_0$ odd. Indeed $v_2(H)=v_2(r)<2h$, so $v_2(j)=v_2(k)=t<h$. Since $r\le31$, $t\le2$. The bounded replay and $3u^3<2^h$ allow $h\ge9$. Therefore $v_2(D)=t+1$, and reduction of $\lambda B D^2$ modulo $2^h$ in (6) gives $r_0+\lambda B\equiv0\bmod8$.

The checker enumerates all these finite parameter choices for $C=3,5,7,9$ and $B=3,5,\ldots,21$. It applies (4) or (6) first, and then the square tests at explicitly stored auxiliary primes coprime to $\lambda C$ or $\lambda B$. Each test is periodic in $h$ with period the order of two at its modulus. The verifier lifts the surviving residues to the least common multiples of the periods and compares the resulting exact sets. For example, $C_0=3$ requires $u=1,\lambda=1$. With $\ell=1$, (4) requires $h\equiv3\bmod6$; modulo $673$, (5) permits only $h\equiv27\bmod48$, which fails modulo five. With $\ell=2$, $h\equiv5\bmod6$ gives the nonsquare three modulo seven in (5).

The results are

- $C_0\ge11$.
- $C_2\ge11$ or $C_2=7$. In the latter branch $u=\lambda=\ell=1,\ h\equiv4\bmod21$, and $(2n-3)^2-7(2j-1)^2=-6$.
- $B\ge23$ or $B=7,15$. Both small branches have $u=\lambda=r=1$. The exponent conditions are $h\equiv4\bmod147$ and $h\equiv5\bmod900$, respectively. The Pell equation is $((B-2)n+3)^2-B(B-2)D^2=4B+1$.

The periodic computation leaves these three branches. Each has a small algebraic point in the required exponent class, so the square tests alone keep that residue at every finite period. The integral-point calculation below resolves all three at every height.

## All-height exclusion of the three small branches

The published bounded-group reduction splits the exponent by parity. Here $u=1$, so write $d=1$ for even $h$ and $d=2$ for odd $h$, and set $n=d z^2$, where $z=2^{\lfloor h/2\rfloor}$. For the outer case use $y=2j-1$ and (5). For either middle case use $y=D=n-2j$ and (6). The equations take the form

$$
a y^2=b d^2 z^4+c d z^2+e.
$$

The coefficients come directly from $7(2j-1)^2=4n^2-12n+15$ and $B D^2=(B-2)n^2+6n-4$. The three quadratics in $n$ have discriminants $-96,116,244$, respectively. Their constant terms are nonzero, so substitution of $n=d z^2$ gives a nonsingular quartic in each case. [Published parity reduction](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/cubic_residue_groups.md)

| Branch | $(a,b,c,e)$ | $d$ | Complete list of $(\lvert z\rvert,\lvert y\rvert)$ | Rows $n=d z^2$ |
| --- | --- | ---: | --- | --- |
| $C_2=7$ | $(7,4,-12,15)$ | 1 | $(1,1),(4,11)$ | 1, 16 |
| $C_2=7$ | $(7,4,-12,15)$ | 2 | $(1,1),(2,5)$ | 2, 8 |
| $B=7$ | $(7,5,6,-4)$ | 1 | $(1,1),(4,14)$ | 1, 16 |
| $B=7$ | $(7,5,6,-4)$ | 2 | $(1,2)$ | 2 |
| $B=15$ | $(15,13,6,-4)$ | 1 | $(1,1)$ | 1 |
| $B=15$ | $(15,13,6,-4)$ | 2 | $(1,2),(4,30)$ | 2, 32 |

Both Magma computations agreed on the complete lists. The first uses `SIntegralLjunggrenPoints` with an empty set of finite primes. The second uses `IntegralQuarticPoints` after multiplying by $a$ and setting $w=ay$: the new equation is $w^2=ab d^2 z^4+ac d z^2+ae$. Its seed at $z=1$ has $w=a$ in the outer case and $w=ad$ in the middle cases. Completeness uses the documented guarantees of the Magma routines. The two calls share the Magma engine. [Magma Handbook](https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/intro-2.html#179)

Apply the exact exponent conditions from the periodic sieve. For $C_2=7$, $h\equiv4\pmod{21}$ leaves $n=16$ and $y=\pm11$. The original label $j\equiv2\pmod7$ requires $y\equiv3\pmod7$, so $y=-11$ and $j=-5$. For $B=7$, $h\equiv4\pmod{147}$ leaves $n=16$, $D=14$. For $B=15$, $h\equiv5\pmod{900}$ leaves $n=32$, $D=30$. Both use $D\ge0$ and give $j=1$. Thus every cubic counterexample satisfies

$$
\boxed{C_0\ge11,\qquad C_1\ge23,\qquad C_2\ge11.}
$$

Run `magma verification/check-cubic-small-groups.m` from the repository root or paste the script into the online calculator. The run on Magma V2.30-1 completed all six comparisons and printed the success line in 35.289 seconds of reported Magma time. The enumeration is over all integral points of six fixed curves, with no row-height cutoff. [Replay script](../verification/check-cubic-small-groups.m) · [Magma calculator](https://magma-maths.org/calc/)

## Square and twice-square rows

These restrictions use the two factors $X-1,X+1$ to control allocations even when the quotient lifts are small. If the odd cofactor $u$ is a square, parity of $h$ puts $n$ in one of these two cases. In either case $X$ is even, the two factors are coprime, and every odd component of $u$ is active, so $u\mid j$ and $u\mid k$.

### Square rows force mixing at $n-1$

Suppose $n=X^2$. Split $Q_1=UV$ according to the low labels, so $U\mid j$ and $V\mid j-1$. For each sign $\epsilon=\pm1$ set

$$
\gamma=\frac{X+\epsilon}{\gcd(X+\epsilon,U)}
       \frac{X-\epsilon}{\gcd(X-\epsilon,V)}.
$$

This is the least positive $\gamma$ with $X+\epsilon\mid\gamma j$ and $X-\epsilon\mid\gamma(j-1)$. A component assigned to the opposite label is coprime to the corresponding shifted column. If $\lambda=3$, the omitted factor three divides neither $j$ nor $j-1$ since $j\equiv2\pmod3$.

Write $\gamma j=(X+\epsilon)a$ and $\gamma(j-1)=(X-\epsilon)b$. Subtraction gives $\gamma=X(a-b)+\epsilon(a+b)$. With $q=-\epsilon(a-b)$ this yields

$$
2\gamma j=q(X^2-1)+\gamma(1+\epsilon X).
\tag{11}
$$

Minimality gives $\gcd(q,\gamma)=1$. Indeed, dividing (11) by any common divisor yields both required divisibilities with a smaller $\gamma$, since $X-1$ and $X+1$ are odd. If $\gamma<X-1$, the column range and (11) give $0\le q\le\gamma$: the numerator defining $q$ is greater than $-\gamma(X+1)$ and less than $\gamma(X^2-1)+\gamma(X+1)$, so $-1<q<\gamma+1$.

Set $z=q-\gamma$. Modulo $M=(X^2-2)/2$, the consecutive-factor condition gives

$$
M\mid (z+\epsilon\gamma X)^3-4\gamma^2(z+\epsilon\gamma X).
$$

Use $X^2\equiv2\pmod M$ to reduce the right-hand side to

$$
R=z(z^2+2\gamma^2)+\epsilon\gamma(3z^2-2\gamma^2)X.
\tag{12}
$$

Equation (11) and $u\mid j,X^2$ give $z\equiv\epsilon\gamma X\pmod u$ and $z^2\equiv0\pmod u$. Substitution in (12) gives $u\mid R$. Since $\gcd(u,M)=1$, we obtain $uM\mid R$. The remainder is nonzero for $X\ge8$ when $\gamma<X-1$. If it vanished, $R\equiv q^3\pmod\gamma$ and coprimality would force $\gamma=1$. The two possibilities $z=0,-1$ then give $R=-2\epsilon X,-3+\epsilon X$, respectively.

For $\gamma<X-1$ we have $|z|\le\gamma$, so $|R|\le(2X+3)\gamma^3$. For $\gamma\ge X-1$, use $u\le X^2$ directly. Both cases give, for each sign,

$$
\boxed{\gamma^3\ge \frac{u X}{5}\qquad (X\ge8).}
\tag{13}
$$

In the first case use $5(X^2-2)\ge X(4X+6)$ for $X\ge8$. In particular $\gamma\le18$ would imply $n\le (5\cdot18^3)^2<10^9$, where the bounded replay excludes the row. If there are exactly two active odd prime components at $n-1$, each of $X\pm1$ has one at these heights, and both low labels are nonempty. One of the orientations then has $\gamma=\lambda\le3$. Thus a square counterexample requires at least three active odd primes at $n-1$. [Nonempty label groups at $n-1$](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/cubic_residue_groups.md)

### Twice-square rows constrain the middle allocation

Suppose $n=2X^2$. Then $\lambda=1$ since $n\equiv0$ or $2\pmod3$. For $B_\pm=\gcd(B,X\pm1)$ and $A_\pm=(X\pm1)/B_\pm$, we have $B=B_-B_+$ and $A=A_-A_+$. Write $H=Q_1Ar$ and $H_1=Q_1B^2s$, so $Ar-B^2s=1$. The bound on $H_1$ gives $s\le A^2/(2AB+1)<A/(2B)$.

Multiplying $B^2s+1$ by $A_-^2$ and using $A_-B_-\equiv-2\pmod{A_+}$ gives $A_+\mid 4sB_+^2+A_-^2$. With the signs reversed, $A_-\mid 4sB_-^2+A_+^2$. Use positivity, $s<A/(2B)$, and $B_\pm/A_\mp=B/(X\mp1)$ to obtain

$$
A_+<\frac{3X+1}{X-1}A_-^2,\qquad A_-<\frac{3X-1}{X+1}A_+^2.
\tag{14}
$$

For $X\ge6$ these force $A_-^3>A/5$ and $A_+^3>A/3$. When $B$ is a positive fixed proportion of $X$, both $A_\pm$ and both $B_\pm$ are bounded below by a positive constant times $X^{1/3}$.

In particular, if $B\mid X-1$, then (14) with $A_+=X+1$ gives $B^2<(X-1)(3X+1)/(X+1)<3X$. If $B\mid X+1$, it gives $B^2<(X+1)(3X-1)/(X-1)<3X+6$ for $X\ge6$. Since $u^2\mid r$ and $r<B/2$, either single-factor allocation forces

$$
4u^4<B^2<3X+6.
\tag{15}
$$

Thus that allocation requires $u=O(n^{1/8})$. The inequality $r<B/2$ follows from the earlier $D^2>3n-2$, which gives $H<(n-1)(n-2)/4$. [Cubic discriminant and residue-group bounds](https://raw.githubusercontent.com/plasma-ai/erdos/main/wiki/research/erdos_699/remaining/details/cubic_residue_groups.md)

### Twice-square rows with an outer group close to one full factor

Let $C=C_0$ or $C_2$, and use $x=k$ or $x=j$, respectively, as in (3). For either sign write $F=X+\epsilon$, $G=X-\epsilon$, and put $a=F/\gcd(C,F)$ and $b=\gcd(C,G)$. Then $C=bF/a$ and $M/C=aG/b$. Write $m=ab$, the product of the missing factor of $F$ and the extra factor from $G$. Assume $X>m+1$ for the calculation below. For fixed $m$, the complementary range gives finitely many explicit rows.

Reducing (3) modulo $C$ after cancelling $C$ gives $\ell(M/C)\equiv1\pmod C$, since $x\equiv2\pmod C$ and $n-1\equiv1\pmod C$. Multiplying by $b$ and reducing modulo $F/a$ gives $-2\epsilon a\ell\equiv b\pmod{F/a}$. Consequently

$$
2a^2\ell=tF-\epsilon m,\qquad 1\le t\le 2m-1,\qquad t\text{ odd}.
$$

The range follows from $0<\ell<C$ and $m<F$. Parity follows from $F,m$ odd. Substitution in (3) gives $m x(x-1)=(2X^2-1)(t(X^2-1)-\epsilon mX+m)$. Set $Z=\epsilon X$ and $w=m(2x-1)$ to get

$$
w^2=8mt Z^4-8m^2 Z^3+4m(2m-3t)Z^2+4m^2 Z+m(4t-3m).
\tag{16}
$$

The coefficient valuations in ascending order are $(0,2,2,3,3)$. Their lower Newton polygon at two has a single segment of slope $3/4$, so each root has valuation $-3/4$. The product of the roots of any factor over $\mathbb Q_2$ must have integral valuation, so the factor has degree divisible by four. Thus the quartic is irreducible over $\mathbb Q_2$ and has distinct roots. The point $(Z,w)=(1,m)$ supplies a rational seed for integral-point enumeration. To recover a candidate, require $Z$ even, $m\mid Z^2-1$, and $w/m$ an odd integer. Then check the original missing and extra factors, the appropriate column range and residue label. Hence each fixed bound on $m$ gives an effectively finite branch even though the outer group itself may grow.

The actual column also forces $\gcd(t,m)=1$. For $p^e\Vert a$, the group allocation gives $p^e\Vert F$ and $p\nmid b$. Thus $tF=2a^2\ell+\epsilon m$ has order exactly $e$ at $p$. For $p\mid b$, the quantities $a,\ell,F$ are units at $p$, since $p\mid C$ and $\ell(M/C)\equiv1\pmod C$. Reducing $tF=2a^2\ell+\epsilon m$ again gives $p\nmid t$. Also $u\mid x$ implies $u\mid\ell$ by (3). Since $\sqrt u\mid X$, reducing the same equation modulo $\sqrt u$ gives $t\equiv m\pmod{\sqrt u}$. Once $m=1$ is excluded, we have $t\ne m$ by coprimality. The difference is even, so $2\sqrt u\le |t-m|\le m-1$. Consequently $m\ge 2\sqrt u+1$. If $X\le m+1$ this bound follows directly from $X\ge4\sqrt u$ for $h\ge5$ on this branch. The smaller $h$ is covered by the bounded replay.

Magma V2.30-1 returned the following complete lists for the four quartics with $m\le3$, including the coprimality control $m=t=3$.

| $(m,t)$ | $(Z,\lvert w\rvert)$ |
| --- | --- |
| $(1,1)$ | $(-2,13),(-1,3),(0,1),(1,1)$ |
| $(3,1)$ | $(-1,9),(1,3),(2,3)$ |
| $(3,3)$ | $(-2,39),(-1,9),(0,3),(1,3)$ |
| $(3,5)$ | $(-4,183),(-2,45),(-1,9),(1,3)$ |

Each list has $X\le m+1$, so together with the bounded replay these exclude $m\le3$ for both orientations of either outer group. In particular $C_0$ and $C_2$ cannot equal $X\pm1$. Inequality (15) also rules out $B=X\pm1$ once $X\ge6$. Run `magma verification/check-cubic-square-splits.m` or paste that script into the online calculator. The four checks took 13.63 seconds of reported Magma time. A wider batch reached the web calculator time limit at $(m,t)=(5,1)$. The following arithmetic closes $m=5$ independently of the integral-point routine. [Quartic replay](../verification/check-cubic-square-splits.m) · [Magma Handbook](https://docs.magma-maths.org/v2.30-1/ArithmeticGeometry/EllipticCurvesOverQAndNumberFields/intro-2.html#174)

### Jacobi-symbol exclusion at factor product five

The bound $m\ge2\sqrt u+1$ forces $u=1$ when $m=5$, since $\sqrt u$ is odd. Write $X=2^d$ and $Z=\epsilon 2^d$. Coprimality leaves $t=1,3,7,9$. The pairs $(a,b)$ in the factor allocation are $(5,1)$ and $(1,5)$. In the first case $2a^2\ell=tF-\epsilon m$ gives $t(Z+1)\equiv5\pmod{25}$. In the second case

$$
\ell(M/C)=\frac{(t(Z+1)-5)(Z-1)}{10}\equiv1\pmod5.
$$

Here $Z\equiv1\pmod5$, so the congruence gives $t(Z-1)\equiv5\pmod{25}$. Each of the 16 triples of $t$, sign and factor assignment gives one starting residue for $d$ modulo 20.

At auxiliary primes apply the square test to

$$
f_t(Z)=1+\frac45(2Z^2-1)\bigl(t(Z^2-1)-5Z+5\bigr)=(w/5)^2.
$$

The exact periodic replay lifts each surviving residue to the least common multiple of the old period and the order of two at the new prime. It removes 14 of the 16 triples and gives the following progressions for the other two.

| $t$ | $\epsilon$ | $(a,b)$ | Progression for $d$ | $c=f_t(-4\epsilon)$ |
| ---: | ---: | --- | --- | ---: |
| 1 | $+1$ | $(5,1)$ | $2\bmod311040$ | 993 |
| 9 | $-1$ | $(1,5)$ | $2\bmod933120$ | 2977 |

Both progressions contain the algebraic point at $d=2$, so any collection of square tests alone keeps that exponent. To exclude $d\ne2$, let $r=v_2(d-2)\ge8$. The odd part of the corresponding period divides $d-2$. For any positive odd divisor $e$ of that odd part, put $q=2^re$ and $N=2^q+1$. Then $(d-2)/q$ is odd, so $2^d\equiv-4\pmod N$. Since $4\mid q$, the modulus $N$ is coprime to five, and the square equation implies $c$ is a square modulo $N$.

Both constants satisfy $c\equiv1\pmod4$. The checker proves that for every $r\ge8$ there is an $e$ with

$$
\left(\frac{N}{c}\right)=
\left(\frac{2^{2^r e}+1}{c}\right)=-1.
\tag{17}
$$

For $c=993$ use the witness set $\{1,3,9\}$ and for $c=2977$ use $\{1,3,5,15\}$. In each case every witness divides the required odd part. The orders of two modulo $c$ are 30 and 228. Starting at $2^8$ modulo the relevant order, the doubling orbits have 4 and 18 states. A finite check in each orbit finds a witness satisfying (17). Quadratic reciprocity gives $(c/N)=-1$, which contradicts the square congruence. This use of composite moduli avoids factoring the numbers $2^{2^r e}+1$.

The only possible exponent is therefore $d=2$, giving $n=32$ and excluded by the bounded replay. At that row the first progression's equation gives $x(x-1)=0$, while the second gives $x(x-1)=32\cdot31$. Both fail the admissible column range. Hence in either orientation every outer group on a twice-square counterexample satisfies

$$
\boxed{m\ge\max(7,2\sqrt u+1).}
$$

The Node.js checker verifies the exact periods, auxiliary primes, constants and full doubling orbits with the usual `node verification/check-cubic-quotients.mjs` command. [Exact periodic and Jacobi replays](../verification/check-cubic-quotients.mjs)

### Replay for larger fixed allocation products

The same method works with $u=v^2$ and $Z=\epsilon v2^d$ as long as $m$ is in a fixed tested range. The starting congruences are

$$
t(Z+1)\equiv m\pmod{a^2},\qquad
t(Z-1)\equiv m\pmod{b^2},
\quad m=ab,\quad \gcd(a,b)=1.
$$

The first follows from $2a^2\ell=tF-\epsilon m$. For the second use
$\ell(M/C)=(t(Z+1)-m)(Z-1)/(2m)\equiv1\pmod b$ and $b\mid Z-1$.
The condition $\gcd(a,b)=1$ follows from the coprimality of $X-1$ and $X+1$.
For each fixed $m$ the verifier exhausts odd $v,t$, signs and factor splits, using $2v+1\le m$, $1\le t\le2m-1$, $\gcd(t,m)=1$ and $t\equiv m\pmod v$. It starts at the order of two modulo $m^2$ and tests the square quotient of (16) at auxiliary primes up to $100{,}000$. Every refinement tests a complete period. The choice of prime affects runtime and whether the search finds a certificate, while each retained period is exact.

When a finite sieve leaves a nonempty residue set, take its least residue $d_0$ and replace the period by the gcd of the period and all differences from $d_0$. This gives one containing progression. If $d\ne d_0$, use the same odd divisors of the containing period and the same moduli $N=2^{2^r e}+1$ with $r=v_2(d-d_0)$. Now use the full integer right-hand side of (16) at $Z=-\epsilon v2^{d_0}$ as the constant $c$. The check uses the order of two modulo $\operatorname{rad}(c)$. At every state it requires $\gcd(N,c)=1$ and Jacobi symbol $-1$ for $N$ over the squarefree part of $c$. The coprimality check retains primes occurring to even order in $c$, since discarding them from both tests could admit an invalid witness. Because $N\equiv1\pmod4$, reciprocity gives $(c/N)=-1$ and hence a contradiction. When the check succeeds only the small row $n=2(v2^{d_0})^2$ remains. [General verifier](../verification/check-cubic-outer-allocations.mjs)

Run `node verification/check-cubic-outer-allocations.mjs` from the repository root. Across the odd products $7\le m\le97$, the starting congruences retain 11,016 parameter choices. The square tests exclude 10,920. The Jacobi checks reduce the other 96 to explicit rows with $n\le18432$. With the argument `99` the range is $7\le m\le99$ (about nine minutes): 11,480 parameter choices, 11,382 excluded by the square tests, 97 reduced by the Jacobi checks, and family II at $m=99$ reduced to the row $n=2\cdot98^2=19208$ by the separate orbit check `node verification/check-cubic-m99-jacobi.mjs` ([below](#replay-for-larger-fixed-allocation-products)). The omitted case $X\le m+1$ already has $n\le2\cdot100^2$ throughout the tested range. The bounded cubic replay covers both sets of rows under the original dyadic reduction. Together with the smaller products, this proves at every height

$$
\boxed{m\ge\max(101,2\sqrt u+1)}
$$

for either orientation of either outer group on any twice-square counterexample. This calculation has a cutoff on the allocation product $m$ and has no cutoff on the row height. [Cubic bounded replay](#bounded-replay)

### A reciprocity test for an odd factor of the exponent gap

Suppose the finite sieve puts $d$ in $d_0\bmod P$, with $3\mid P$. Set $Z_0=\epsilon v2^{d_0}$ and write the right side of (16) as $\sum_{i=0}^4 c_i Z^i$. For $d>d_0$ put $r=v_3(d-d_0)$ and choose an integer $e$ dividing the part of $P$ coprime to three. Set $T=2^{3^r e}$ and $N=T^2+T+1$. Then $2^d\equiv 2^{d_0}T^k\pmod N$ for $k=(d-d_0)/(3^r e)$, with $k\equiv1$ or $2\pmod3$. Because $T^2+T+1\equiv0$, the quartic right side reduces to $AT+B$ in the first case and $-AT+B-A$ in the second, where

$$
A=c_4Z_0^4-c_2Z_0^2+c_1Z_0,\qquad
B=c_3Z_0^3-c_2Z_0^2+c_0 .
$$

Here $A$ is divisible by four and $B$ is odd. Write $g=\gcd(A,B)>0$, $a=A/g$, $b=B/g$, and $J=a^2-ab+b^2\equiv1\pmod4$. For $L=aT+b$ use

$$
a^2N=L^2+(a-2b)L+J.
$$

Since $\gcd(a,L)=1$ and $N\equiv J\equiv1\pmod4$, quadratic reciprocity gives

$$
\left(\frac{AT+B}{N}\right)=
\left(\frac{N}{g}\right)\left(\frac{aT+b}{J}\right).
\tag{26}
$$

If $L<0$, its sign contributes one because both $N$ and $J$ are one modulo four. If $|L|=1$, the identity follows directly. The second quartic remainder gives the same formula with $(a,b)$ replaced by $(-a,b-a)$, which preserves $J$. Thus both tests depend only on $T$ modulo the fixed $gJ$. One can check witnesses for each residue of $(d-d_0)/3^r\bmod3$ and each state of the finite orbit of $3^r$ modulo the order of two at $\operatorname{rad}(gJ)$. This gives a possible certificate for $d=d_0$ without enumerating the two-adic orbit. The same checker verifies both forms of (26) for multiples of four $A$ from $-40$ through $40$, odd $B$ from $-39$ through $39$, and $2\le q\le10$, giving 15,120 comparisons. The use of (26) to exclude an additional allocation product remains open.

### Algebraic families that every square test retains

*Status: algebraic proof of the families, and a replayed check that they are the only survivors for $7\le m\le97$. Queue item B3, 5 December 2026.* The right side of (16) factors as

$$
w^2=m\bigl(m+4(2Z^2-1)(Z-1)(tZ+t-m)\bigr),\qquad\text{that is}\qquad m\,x(x-1)=(n-1)(Z-1)(tZ+t-m),
$$

with $n=2Z^2$. Write $m-1=K=v_02^{d_0}$ with $v_0$ odd.

**Proposition 7.** For every odd $m\ge3$ the following parameter choices $(v,t,\epsilon,a,b)$ have an exact solution of (16) at the exponent shown. Each satisfies $2v+1\le m$, $\gcd(t,m)=1$, $t\equiv m\pmod v$ and both starting congruences.

| Family | $(v,t,\epsilon,a,b)$ | Point | Column | Reflected constant $c=f(-Z_0)$ |
| --- | --- | --- | --- | --- |
| I | $(v_0,1,+1,m,1)$ | $Z_0=K$, $d=d_0$ | $x=0$ | $16K^3-8K+1$ |
| II | $(v_0,2m-1,-1,1,m)$ | $Z_0=-K$, $d=d_0$ | $x=n$ | $16K^4-16K^3-8K^2+8K+1$ |
| III, if $m+1=2^k$ | $(1,2m-1,-1,m,1)$ | $Z_0=-(m+1)$, $d=k$ | $x=n-1$ | $16m^4+48m^3+24m^2-24m-7$ |

Here $f=w^2/m^2$ is the square quotient used at the auxiliary primes.

*Proof.* Substitute into the factored form. In I, $t=1$ and $Z=m-1$ make $tZ+t-m=0$, so $x(x-1)=0$. In II, $tZ+t-m=-2(m-1)^2=-n$ and $Z-1=-m$, so $x(x-1)=n(n-1)$. In III, $tZ+t-m=-2m^2$ and $Z-1=-(m+2)$, so $x(x-1)=(n-1)\cdot2m(m+2)=(n-1)(n-2)$. In I, $Z+1=m$ gives $t(Z+1)\equiv m\pmod{m^2}$. In II, $t(Z-1)-m=-2m^2$. In III, $t(Z+1)-m=-2m^2$. The other congruence has modulus one. The remaining conditions hold because $v_0\mid m-1$ and $v_0\le(m-1)/2$. $\square$

*Consequences.*

1. These solutions give $X=|Z_0|\le m+1$ and an inadmissible column, so they are not counterexamples. But the value of $f$ at $d_0$ is a square, so it passes the square test at every auxiliary prime. Hence no set of congruence or square tests removes $d_0$ from these branches, for any $m$. Each $m$ leaves at least two progressions that only a separate argument for $d\ne d_0$ can close. In this note that argument is the Jacobi step (17), with the reflected constant $c$ of the table.
2. That step depends on the orbit of two modulo $\operatorname{rad}c(m)$, where $c$ is the value of a fixed irreducible cubic or quartic. Both are irreducible over $\mathbb Q$, and the cubic has discriminant $2^8\cdot101$. So the method needs $m$ fixed. A version uniform in $m$ would need quadratic reciprocity in the fields of these polynomials, uniformly over the doubling orbit. That is the lead recorded for B3.
3. The replay confirms that nothing else survives in the tested range. For $7\le m\le97$ the square tests exclude 10,920 of 11,016 branches, and the 96 that reach the Jacobi step are exactly families I and II for each of the 46 values of $m$, together with family III at $m=7,15,31,63$. The minimum residue is $d_0$ in every case. The earlier table at $m=5$ is families I and II, with $c=993$ and $2977$. At $m=99$ the same holds, 47 branches of families I and II, except that the family II branch needs the separate orbit check below; its quotient constant is $c=1460653937=19\cdot76876523$.

*Bounded experiment for 3; consequence 1 and the table are algebraic.* `node verification/check-cubic-outer-allocations.mjs` checks the 1,008 family points for odd $3\le m\le1001$ exactly, together with their initial residues, and asserts the family counts above. [General verifier](../verification/check-cubic-outer-allocations.mjs)

## Bounded replay

Run `node verification/check-cubic-quotients.mjs 30000000` from the repository root. In this height range there are $161$ rows satisfying the known dyadic reduction. The row-one CRT generates $472$ admissible columns, $146$ also pass row zero, and none passes every low label. The checker factors the three short numerator factors, retains active $3$-powers at their full height, compares CRT against direct columns through $n=500$, and checks full Lucas on any low survivor. The individual quotient controls $(n,j,t,p)=(20480,5,0,5)$ and $(32,6,2,5)$ both have $f_p=1$ and give the extra order in the predicted shifted product.

On row one, the four columns $j=5,6,25,26$ at $n=56$ test both destinations of the lift at each low label for $p=5$. The columns $j=9,10,27,28$ at $n=64$ repeat this at the active endpoint $p=3$, where the full component is $3^2$.

The same checker tests (11) and (12) in both orientations on three square-row columns, including $(n,j,u)=(147456,33705,9)$. It also checks the two divisibilities behind (14) with $(X,B,s)=(16,5,2)$ and $(56,3,116)$, one on each side of the factor split.

For (19) and (20), the checker evaluates both positive products on all 1,984 columns $4\le j<n/2$ of the multiples of eight from $16$ through $256$. It checks the required cubes of row-one and row-two components whenever the corresponding local label holds, including an inactive single three on row two. It verifies 2,252 exact orders and 1,561 lower bounds at two across the two products. It also proves the polynomial identities behind (27) and (28) by evaluation on a $10\times10$ grid in $(n,H)$, which exceeds their degrees $6$ and $3$.

The row-only calculation retains 96 of the 161 rows through $30{,}000{,}000$ when $W_0^2L$ is set to one and 85 with its actual value. Running the same command with argument $1000000000$ tests 387 rows, with 1,470 row-one columns and 240 that also pass row zero. No column passes every low label. Inequality (10) retains 238 rows with unit lifted mass and 207 with the actual mass. The statistic assigns a unit factor at a component whose quotient is one, since that component already rules out a bad column by its size. The CRT replay still checks all rows in the original dyadic range.

An exact square test through $h=10{,}000$ checked 477, 69 and 12 exponents in the progressions for $C_2=7$, $B=7$ and $B=15$, respectively. For each exponent substitute $n=2^h$ in (5) or (6) and square the floor integer square root of the resulting integer. Only the small inadmissible cases above were squares.

The open cubic regime allows growing allocation products, growing gaps in (24) and (25), and small orders at two. In the first allocation experiment beyond the earlier replayed range, the capped check at $(m,v,t,\epsilon,a,b)=(99,49,197,-1,1,99)$ leaves the containing progression $d\equiv1\bmod23094720000$. This branch is family II of Proposition 7 at $m=99$, with $K=98=49\cdot2$. Its reflected constant is $3^4\cdot11^2\cdot19\cdot76876523=14315869236537$. The full modular orbit has 38,064,972 states. The orders of two at all four primes have two-adic order one, so $2^{2^r e}+1$ is coprime to this constant for all $r\ge9$ and odd $e$.

A separate exact probe checked the bases at the two primes occurring to odd multiplicity in the constant, $19$ and $76876523$. Start both at $2^{512}$ modulo their prime and square both on each step. For each state test the 90 positive divisors $e$ of $45106875=23094720000/2^9$ by comparing the quadratic characters of one plus the two bases raised to $e$. A bit array of square residues at the larger prime makes the cycle practical. The pair returns after 19,032,486 states, and every state had a divisor with opposite characters. *Status: replayed certificate. Quick task Q1, 5 December 2026.* The probe is `node verification/check-cubic-m99-jacobi.mjs` (about a minute). It recomputes the constant and its factorization, checks that the orders of two at $3,11,19,76876523$ are $2\bmod4$, so that $\gcd(N,c)=1$, and asserts the witness at every state of the 19,032,486-state cycle. The allocation verifier with argument `99` hands this branch to it only when the retained residues have least element $1$ and their containing period is a multiple of $23094720000$, and it checks every other $m=99$ branch itself. The checked range is now $m\le99$, which gives the boxed bound $m\ge101$ above. Each further product needs its own replay, since Proposition 7 shows that the Jacobi step must be redone for every $m$.
