## Bounds B and E

Let $T$ be a real $2\times2$ matrix with $\|T\|_F=1$ and let
$u_1,u_2,u_3,u_4$ be unit vectors in the real plane. Write
$L(w)=\|Tw\|_2$. We prove

$$
\tag{B}
2L(u_3-u_4)+
\sum_{\sigma,\tau=\pm1}L(u_1+\sigma u_2+\tau(u_3+u_4))\le8,
$$

$$
\tag{E}
\sum_{\sigma,\tau,\rho=\pm1}L(u_1+\sigma u_2+\tau u_3+\rho u_4)\le12.
$$

All signs in a sum vary independently. Matrices of smaller Frobenius
norm follow by scaling, including the zero matrix.

### A bound for a pair of columns

Define $d_1=(u_1+u_2)/2$, $d_2=(u_1-u_2)/2$ and
$e_1=(u_3+u_4)/2$, $e_2=(u_3-u_4)/2$. The vectors in each pair are
orthogonal, and their squared lengths sum to one. Write
$d_i=\sqrt{a_i} f_i$ and $e_j=\sqrt{b_j}g_j$ with $(f_1,f_2)$
and $(g_1,g_2)$ orthonormal. When one vector vanishes, choose its
direction by orthogonal completion. Put $x_i=L(f_i)^2$ and
$y_j=L(g_j)^2$. The trace condition implies that both $x$ and $y$
are probability vectors. We use

$$
(a_1,a_2)=(a,A),\quad (b_1,b_2)=(b,B),\quad
(x_1,x_2)=(x,u),\quad (y_1,y_2)=(y,v).
$$

Each pair sums to one. For each $i,j$ set
$\Psi_{ij}=(L(d_i+e_j)+L(d_i-e_j))/2$. Temporarily write
$p=a_i$, $q=b_j$, $z=x_i$, $w=y_j$. Then

$$
\tag{1}
\Psi_{ij}^2\le pz+qw,\qquad
\Psi_{ij}^2\le
\begin{cases}
pz+q(1-z)& p\ge q,\\
qw+p(1-w)& q\ge p .
\end{cases}
$$

The first estimate is the quadratic mean bound and the parallelogram
identity. For the second, express the two norms as maxima of inner
products with unit vectors $r,s$. Their half-sum and half-difference
can be written as $\alpha t,\beta t'$ with $t,t'$ orthonormal,
$\alpha,\beta\ge0$ and $\alpha^2+\beta^2=1$. This also covers
$r=\pm s$. Cauchy–Schwarz bounds the square of the maximum by the
maximum over such bases of

$$
p(t\cdot Tf_i)^2+q(t'\cdot Tg_j)^2 .
$$

Indeed the maximizing linear expression equals $\Psi_{ij}\ge0$.
For $p\ge q$ the display is bounded by
$(p-q)z+q(\|T^Tt\|^2+\|T^Tt'\|^2)=(p-q)z+q$.
The other case interchanges the terms. In particular
$\Psi_{ij}^2\le\max(p,q)$.

### Proof of B

Divide its left side by four. The result is
$\Psi_{11}+\Psi_{21}+\sqrt{Bv}$. Interchanging $d_1,d_2$ if needed,
take $a\ge A$. The order of $b,B$ is unrestricted.

**Large $b$.** Suppose $b\ge3/4$. If $b\ge a$, (1) gives
$\Psi_{i1}^2\le b-(b-a_i)v$. By concavity of the square root and
Cauchy–Schwarz,

$$
\Psi_{11}+\Psi_{21}+\sqrt{Bv}
\le 2\sqrt{b-(b-1/2)v}+\sqrt{Bv}
\le \sqrt{b(4+B/(b-1/2))}\le 2 .
$$

The last inequality follows from $bB\le4B(b-1/2)$.
If $a>b$, use $\Psi_{11}\le\sqrt a\le1-A/2$ and

$$
\Psi_{21}+\sqrt{Bv}\le \sqrt{b-(b-A)v}+\sqrt{Bv}
\le \sqrt{1+AB/(b-A)}\le1+A/2 .
$$

Here $b-A\ge B$ and $b-A>0$.

**Small $b$ with $A\ge2b$ and $A>0$.** For $b\le3/100$, the
quadratic mean estimate in (1) followed by Cauchy–Schwarz with
weights $a,A$ gives

$$
\Psi_{11}+\Psi_{21}
\le\sqrt{1+by/(aA)}\le 1+y/2 ,
$$

since $a\ge1/2$ and $A\ge2b$. The remaining term is at most
$\sqrt{1-y}\le1-y/2$.

**Near $A=0$.** Consider either $b\le3/100,\ A\le2b$ or
$3/100\le b\le3/4,\ A\le1/100$. Both give $(A+b)^2\le b$.
Indeed in the first case $9b^2\le b$. In the second,
$2Ab+A^2\le0.0151<0.0291\le b(1-b)$.
Thus $a\ge b$ and $A\le(A+b)(a-b)$. By (1),

$$
\Psi_{11}^2\le a-(a-b)u,\qquad
\Psi_{21}^2\le Au+by\le (A+b)((a-b)u+y).
$$

The arithmetic–geometric mean inequality gives

$$
\begin{aligned}
\Psi_{11}&\le1-(A+(a-b)u)/2,\\
\Psi_{21}&\le(A+b+(a-b)u+y)/2,\\
\sqrt{Bv}&\le1-(b+y)/2 .
\end{aligned}
$$

Their sum is at most two, also when $A=b=0$.

**Remaining box.** For $1/100\le A\le1/2$ and
$3/100\le b\le3/4$ use the exact finite check below with (1).
This covers all cases of B.

### Proof of E

Its left side is $4\sum_{i,j}\Psi_{ij}$. By interchanging the
two pairs and swapping directions within either pair, take
$0\le A\le B\le1/2$. For $A\ge3/100$ use the finite check below.
Suppose henceforth $A\le3/100$. If $B=0$, then $A=0$ and the
last term $\Psi_{22}$ vanishes. The other three terms are each at
most one.

First suppose $0<B\le1/4$ and $A\ge B^2/(1-2B)$. Bound
$\Psi_{11}^2$ by $a$ and the other three squares by $pz+qw$
from (1). Applying $\sqrt t\le(1+t)/2$ to the first three gives

$$
\begin{aligned}
\sum_{i,j}\Psi_{ij}
&\le 3-A-B/2-((1-2A)u+(1-2B)v)/2+\sqrt{Au+Bv}\\
&\le 3-A-B/2+B/[2(1-2B)]\le 3 .
\end{aligned}
$$

Indeed $(1-2A)u+(1-2B)v\ge (1-2B)(Au+Bv)/B$.
Completing the square in $\sqrt{Au+Bv}$ yields the second line.

In the rest of the region $a>A/(bB)$. For $B\le1/4$ the ratio is
less than $B/[b(1-2B)]\le2/3$, and for $B>1/4$ it is at most
$0.03/(3/16)=0.16$. Apply (1) and Cauchy–Schwarz with weights $b,B$.

$$
\Psi_{21}+\Psi_{22}\le\sqrt{1+Au/(bB)}\le1+Au/(2bB).
$$

Since $\Psi_{11},\Psi_{12}\le\sqrt a\le1-A/2$, a sum greater
than three requires $A>0$ and $u>2bB$. Using
$\Psi_{12}\le(1+a(1-u)+Bv)/2$ in place of its previous bound
now gives

$$
Bv>2A+(a-A/(bB))u>2abB.
$$

Thus $v>2ab$. For $B\le1/4$ this is impossible because
$a\ge0.97$ and $b\ge3/4$. Otherwise $v>0.97$ and (1) implies

$$
\Psi_{21}+\Psi_{22}\le
\sqrt{0.03+0.75\cdot0.03}+\sqrt{0.03+0.5}
<0.23+0.73<1 .
$$

The first two terms are each at most one, a contradiction.

### Finite checks

Run `python3.11 -IB check_be.py`. The two four-dimensional regions are

| Case | First coordinate | Second coordinate | Third and fourth | Additional constraint |
|---|---|---|---|---|
| B | $A\in[1/100,1/2]$ | $b\in[3/100,3/4]$ | $u,v\in[0,1]$ | none |
| E | $A\in[3/100,1/2]$ | $B\in[3/100,1/2]$ | $u,v\in[0,1]$ | $A\le B$ |

Use closed boxes in units $1/n$ with $n=2^{23}$ for B and
$n=2^{20}$ for E. Round lower endpoints down. All initial upper
endpoints are exactly representable. Coordinates, complements and
all factors in the nonnegative products are bounded by their
corresponding endpoints. The square bounds have denominator
$n^2$, so an upper numerator $k$ gives the norm bound
$\lceil\sqrt{k}\rceil/n$, evaluated by integer square root.

For B the program uses both estimates in (1). If the intervals
for $p,q$ overlap, it uses the larger of the two order-dependent
upper bounds before taking the minimum with the quadratic mean
bound. For E discard boxes where the lower endpoint of $A$ exceeds
the upper endpoint of $B$. Throughout the required portion of each
remaining box, $a\ge b\ge B\ge A$. Thus the four squared caps for
$11,12,21,22$ are $a,a,b,B$. For the last three the program also
takes the minimum with the quadratic mean bound.

If the resulting sum exceeds the target, bisect the longest
interval at its integer midpoint and test both closed children.
No box may be left unresolved. The counts from the complete runs
are as follows. Tested boxes include the ones split, and exclude
the discarded boxes.

| Case | Tested boxes | Certified leaves | Discarded leaves | Target |
|---|---:|---:|---:|---:|
| B | 150361 | 75181 | 0 | 2 |
| E | 28170 | 14049 | 73 | 3 |
