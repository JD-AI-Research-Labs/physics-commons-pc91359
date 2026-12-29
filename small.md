# Analytic end interval for A, C and D

Use the notation of [the reduction](proof.md). Set $0<\lambda\le2^{-20}$, $t=\lambda^2$. The transformation is now $\operatorname{diag}(1,\lambda)$, with right side $\beta\sqrt{1+t}$. We show an upper bound $\beta+t(\beta/2-0.01)$, sufficient by the second derivative bound for the square root.

## Signed columns and the scalar gap

Absorb the signs of the first coordinates into the rows of the Bell matrix, leaving unit inputs $(x_i,y_i)$ with
$$
 x_i=1-d_i,\quad 0\le d_i\le1,\quad
 d_i=t r_i^2/2,\qquad y_i=\lambda r_i\sqrt{1-d_i/2}.
$$
The signed $r_i$ are real. Orient every column $q$ to have nonnegative sum $b$. Write $X=q\cdot x$, $Y=q\cdot y$. Here is the full case table, up to permutations of the inputs and column signs. Strings list coefficients in order 1 through 4, with dots for zeros. One may check it by making the last three row sign changes independently on the forms in the reduction (an overall sign is immaterial).

| Type | Zero-sum columns | Positive-sum columns |
|---|---|---|
| A1 | ..+−, .+−., .+.− | −+++, ++++ |
| A2 | .+−., +−−+ | ..++, .+.+, +++− |
| C1 | ..+−, .+−., .+.− | −+++, +..+, +.+., ++.. |
| C2 | .+−., +−−+, +..− | ..++, .+.+, +.+., ++.. |
| C3 | all six differences | ++++ |
| D1 | ..+−, .+−., +−−+, +..− | −+++, +−++, ++.., ++++ |
| D2 | .+−., +−−+, +−+− | ..++, −+++, +..+, ++.., +++− |

In C3 the scalar objective is at most six. For sorted coordinates $a\ge b'\ge c'\ge d'$ it is $4a+2b'-2d'$. Reinstating the second coordinates costs at most $24\lambda$ by the triangle inequality. This settles C3.

For every other type we may suppose $X\ge1/2$ on all positive-sum columns. Indeed, otherwise round each $x_i$ independently to 0 or 1 with unchanged mean. For $b=2$, if $X<1/2$ then at least two positive entries have $d_i\ge1/4$ since at most three are positive. With probability at least $1/16$ both round to zero. For $b=4$ and $X<1/2$, all four round to zero with probability at least $1/16$. In either event, replacing the rounded zeros by independent fair signs makes the indicated column projection attain both signs (take first all plus, then flip the designated positive entries). Hence the rounded scalar objective before this replacement is strictly less than $\beta$ by strict cancellation for that column and convexity for all others. As it is integral, it loses at least one. Its expectation bounds the unrounded scalar objective from above, giving a gap of at least $1/16>24\lambda$.

## Exact accounting

For positive-sum columns use $\sqrt{X^2+tY^2}\le X+tY^2/(2X)$, and set $W=\sum_{b>0}Y^2/(2X)\le96$ (sum the squared support sizes). For each zero-sum column write $P,N$ for the sums of $d_i$ over positive and negative entries respectively, and put
$$
 F_q=\frac{\sqrt{(P-N)^2+tY^2}-P-N}{t}.
$$
Adding the linear terms in the table gives the following upper bound on the objective:
$$
 \beta+t\big(W+\sum_{b=0}F_q-\eta\big),
 \qquad
 \eta=r_1^2\text{ for C1 and zero otherwise.}
$$
In fact the positive columns sum to $\beta$ at $x_i=1$. At each index the sum of their coefficients equals the number of zero-sum columns using it, with an excess of two at index 1 in C1.

A full zero-sum column can be split along either matching of positive to negative entries, with $F_q$ bounded above by the sum of the two pair corrections. For a difference with parameters $u,v$,
$$
 F_{ij}\le 1-g(u,v),\qquad g(u,v)=\frac{(1+uv)^2}{2+u^2+v^2}.
$$
Indeed $r\mapsto r\sqrt{1-tr^2/4}$ has derivative between zero and one on the allowed interval. Thus
$F_{ij}\le |u-v|\sqrt{1+(u+v)^2/4}-(u^2+v^2)/2$.
Subtract this upper bound from one and rationalize. The numerator becomes $(1+uv)^2$, while the denominator is at most $2+u^2+v^2$.

Let $K$ count pairs after splitting. It is $\beta/2$ except in C1 where it is three. Use the following three facts.

* $g(u,v)$ is at least half the squared inner product of the normalized vectors $(1,u),(1,v)$, since $2+u^2+v^2\le2(1+u^2)(1+v^2)$. The three losses on any triangle sum to at least $3/8$. Indeed the sum of three unit rank-one projectors has trace three and squared Frobenius norm at least $9/2$, by Cauchy–Schwarz on its two eigenvalues.
* On every line except C3 the graph joining opposite signs in zero-sum columns contains a triangle. Averaging over the two matchings in each full column thus loses at least $3/16$. Also $g(u,v)+u^2+v^2\ge1/2$, by multiplying through and using $2uv\ge-u^2-v^2$.
* If two adjacent indices both have $|r_i|\ge32$, choose a matching using that edge. Its loss alone exceeds 100, since with $m=\min(|u|,|v|)\ge32$ and $M=\max(|u|,|v|)$ we have $g\ge(mM-1)^2/(2+2M^2)$. This settles that case even with $W\le96$. In C1 also discard $|r_1|\ge32$ using $\eta$.

If every $|r_i|\le2048$ then $|y_i|\le1/512$ and $W\le8(4/512)^2<0.001$. The averaged triangle loss suffices. So take an index $i$ with largest $|r_i|>2048$. Every neighbor has $|r_j|<32$.

## Estimates when an index is large

In $W$ we may keep at most two designated indices and set the other $d_j,y_j$ to zero whenever their $|r_j|<32$, adding 0.003 to the resulting bound $W_0$ provided each resulting $X_0\ge1$. Indeed $|X-X_0|\le4\cdot512t\le2^{-29}$, $|Y-Y_0|\le128\lambda\le1/8192$, $|Y_0|\le2$. Thus the increase per term is at most
$$
 \frac{(2+1/8192)^2-4+4\cdot2^{-29}}{2(1-2^{-29})}<0.0003 .
$$
There are at most eight terms.

For a zero-sum column containing a single dominant index $i$ with $|r_i|>2048$ and every other participating $|r_j|<32$, orient it with $i$ positive. Then
$$
 F_q\le\frac{Y^2}{2(P-N)}-\frac{2N}{t}
 \le 1-d_i/2+0.10-\frac{2N}{t}.
$$
Indeed $P-N\ge d_i(1-3/4096)$ and $|Y|/\sqrt{2d_i}\le\sqrt{1-d_i/2}+3/64$. For a pair replace 3 by 1 in both estimates and 0.10 by 0.04. A triangle of three differences with one such large vertex therefore has total correction at most $3-d_i+0.08-1/2$, by combining the two negative terms $-r_j^2$ with the remaining pair loss.

### A1 and C1

In A1 choose the largest of indices 2 through 4 in absolute parameter, calling its $d$ value $p$ and its second coordinate $b'$. Call the data for index 1 $z,a$. The other two parameters are below 32 in magnitude by the triangle restriction (or all three are below 32). Keeping the designated two gives
$$
 W_0=\frac{(a-b')^2}{2(2+z-p)}+\frac{(a+b')^2}{2(4-z-p)}
 \le p+1/3
$$
by [the scalar estimates](scalars.md). If the chosen triangle parameter has magnitude at most 2048, $p\le2^{-19}$ and its triangle loss of $3/8$ suffices. Otherwise the improved triangle bound gives total correction at most $3+1/3+0.003+0.08-1/2<2.99$.

In C1 the largest index is in the triangle, all other parameters have magnitude below 32 and $W_0=d_i$ by the two positive columns containing it. The improved triangle estimate suffices.

### A2

If the largest index is 2 or 3, all others have magnitude below 32. Keeping it alone gives $W_0=d_i$. The pair costs at most one and the full zero column costs at most $1-d_i/2+0.10$. The total is at most $2.603$.

Otherwise keep indices 1 and 4, with data $(z,a)$ and $(p,b')$. The remaining two satisfy $|r_j|<32$. Then
$$
 W_0=p+\frac{(a-b')^2}{2(2-z+p)} .
$$
For the full zero column $P=z+p>0$, $N=d_2+d_3$. Its correction is at most
$$
 \frac{(a+b')^2}{2P}+0.10-r_2^2-r_3^2 .
$$
Indeed $N/P\le2/4096$, $|a+b'|/\sqrt{2P}\le\sqrt2$ and the remaining contribution to $|Y|/\sqrt{2P}$ is at most $2/64$. The extra amount is at most $(\sqrt2+2/64)^2/(1-2/4096)-2<0.10$. Adding the pair and using [the second scalar estimate](scalars.md) gives at most $13/6+0.10+0.003+1/2<2.99$.

### C2, D1 and D2

Every other index is adjacent to the largest. Keep only this largest index and write $d=d_i$. Each positive column in which it has coefficient $+1$ contributes at most $d/2$ to $W_0$, since $y_i^2=d(2-d)$ and $X_0\ge2-d$. A negative occurrence contributes at most $d(2-d)/(2(2+d))$. Let $k$ count the zero-sum columns containing the index, and $l$ the full ones among those. The table gives $k\le3$, $l\ge1$, and at most one negative occurrence in the positive-sum columns. From the coefficient balance,
$$
 W_0\le kd/2+2d/(2+d)\le kd/2+2/3.
$$
Each zero-sum column using the index costs at most $1-d/2+0.10$, saving an additional unit relative to the pair count when full. Other columns cost at most their pair count. The total is at most $K-l+0.10 k+2/3+0.003<K-0.01$. This completes the end interval.
