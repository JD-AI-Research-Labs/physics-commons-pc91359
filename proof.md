# Locality with four planar settings on one side

**Theorem.** In [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201), if either party has at most four settings, the statistics are local. There is no bound on the other finite list. We do not assume orthogonality or a discrete set of angles.

Transpose if necessary and pad the first list by repetitions to length four. Put $u_i=(\cos\alpha_i,\sin\alpha_i)$, and $T=\operatorname{diag}(c,s)$. By separation of the convex hull of sign products, followed by optimization of each unit vector on Bob's side, it suffices to show
$$
 \sum_{q\text{ column of }M}\|T\sum_i q_i u_i\| \le
 \beta(M):=\max_{a\in\{\pm1\}^4}\sum_q |a\cdot q| .
$$
We can reflect and interchange axes, and by scaling it suffices to take $c\ge s\ge0,\ c^2+s^2=1$. Both outcomes can be flipped together with an independent fair coin to restore zero marginals.

## A finite reduction independent of Bob's list length

For each fixed number of columns the left side is convex in $M$. The unit ball $\beta\le1$ is a bounded polytope since the sign products span matrix space. It suffices to check its vertices. Delete any zero columns, which leaves a vertex since a nontrivial segment would lift by filling in zeros.

Let $a$ run over the eight signs with first entry positive. The planes $a\cdot q=0$ partition column space into pointed closed chambers (use closures of the full-dimensional regions). A chamber's extreme rays lie on three independent planes. Taking primitive integer normals to all such triples, modulo sign, gives 20 directions $Q$, the twelve two-coordinate signed pairs and the eight full signs. Each column in a chamber is a positive combination of linearly independent chamber rays. Indeed, slice the pointed polyhedral cone by a strictly positive linear functional, express the point in the resulting polytope by vertices, and eliminate dependencies. For each $a$, all terms in this column have consistent signs, allowing zeros.

Split the columns accordingly, calling the resulting positive weights $w$. Their cost rows are $H_{aq}=|a\cdot q|$. The columns of $H$ used in the split are independent on the tight rows $Hw=1$ (row by row). Otherwise a small change of weights in both directions along a kernel vector preserves nonnegativity and all inequalities. Recombination gives distinct matrices by independence within each original column, contradicting extremality. In particular no ray repeats up to sign, at most eight occur, and their weights, extended by zeros, form a vertex of $w\ge0,\ Hw\le1$.

The [enumeration](enumerate4.py) works in integers. For each support of size $k=1,\ldots,8$, modulo signed row permutations, it chooses $k$ tight rows and computes a primitive null vector of the augmented system with last column $-1$. Only one-dimensional kernels with positive entries give candidates. The last entry is the denominator. The code checks feasibility and deduplicates the weighted orbits. This gives 26 nonzero orbits, 988 vertices including zero.

We must allow recombination before testing extremality. For each representative, enumerate set partitions with relative signs inside blocks. Adding a vector to a block requires consistent signs on every projection $a$. This is equivalent to checking the block sum because existing nonzero projections do not cancel. There are 762 choices across the representatives. Retain a split form if **some** recombination has tight sign products spanning the entire space of the recombined matrix. This necessary vertex test uses the vector with Bob's signs equal to the signs of the projections, zero at ties, and one additional vector supported in each tied column. The former is the average over ties and the latter are half-differences. These vectors span exactly the active normals. The triangle inequality then bounds the recombined objective by the split one.

Here are all surviving split forms. Digits denote the corresponding $u_i$, and each parenthesis denotes the norm after applying $T$. The right column is the unnormalized classical bound.

| Form | Terms | Bound |
|---|---|---:|
| CHSH | (3−4), (3+4) | 2 |
| A | (3−4), (2−3), (2−4), (1−2−3−4), (1+2+3+4) | 6 |
| B | twice (3−4), all four (1±2±(3+4)) | 8 |
| C | (3−4), (2−3), (2−4), (1−2−3−4), (1+4), (1+3), (1+2) | 8 |
| D | (3−4), (2−3), (1−2−3−4), (1−2−3+4), (1−2+3+4), (1−4), (1+2), (1+2+3+4) | 10 |
| E | all eight (1±2±3±4) | 12 |

For CHSH the half-sum and half-difference are orthogonal with squared lengths adding to one. Cauchy–Schwarz and $\|T\|_F=1$ give the bound (complete any zero direction orthogonally). See [B and E](proof_be.md) for two further bounds valid at every axis ratio.

## A, C and D at positive axis ratios down to $2^{-20}$

Use $\lambda=s/c$. After dividing through by $c$, the required bound is $\beta h(\lambda)$ with $h=\sqrt{1+\lambda^2}$ and transformation $\operatorname{diag}(1,\lambda)$. Check the stronger bound $\beta(h(\lambda)-\lambda^2/128)$ at 81 nodes, namely 1 and $(m/4)2^{-e}$ for $1\le e\le20$, $4\le m\le7$. The objective for any fixed list is convex in $\lambda$. On an interval of length $l$ the chord of $h$ exceeds it by at most $l^2/8$ since $h''\le1$. Here $l$ is at most a quarter of the smaller endpoint, so interpolation proves the full bound.

At each node, take a global maximizing pair of lists in the bilinear objective, which exists by compactness. Each Alice unit vector supports its own linear functional with Bob fixed. The functional is a nonnegative multiple of that vector, possibly zero. Reflecting either coordinate of every vector on both sides preserves the objective. Set the first Alice vector in the first quadrant and consider the 64 choices of quadrants for the others.

Within each quadrant, before reflection, parameterize by
$$
 u(t)=\frac{(1-t^2,2t)}{1+t^2},\qquad 0\le t\le1 .
$$
For $a\le t\le b$ the intersection $v=((1-ab),a+b)/(1+ab)$ of the two endpoint tangents satisfies $v\cdot u(t)-1=2(t-a)(b-t)/((1+ab)(1+t^2))\ge0$. If this box contains the optimizer, replacing all four vectors by the reflected intersections therefore cannot decrease its objective with that Bob list. Optimizing Bob anew gives a computable upper bound for such a maximizer. **No assertion about a fixed arbitrary input list attaining its maximum at the intersection is needed.** If the bound fails, bisect one interval and visit both children.

The [checker](tangent.cpp) uses dyadic interval endpoints in units of $2^{-30}$ and scales the transformed intersections by $S=2^{58}$. Truncation toward zero loses less than one unit per coordinate, so adding nine to each integer square-root floor covers the norm error for at most four terms. The right side uses a floor for $S h$ and an exact integer $S\lambda^2/128$. Floating point only chooses a subdivision and seeds a square root corrected in both directions with exact integer comparisons. Failure to certify a singleton grid interval in all four coordinates exits unsuccessfully.

All scaled coordinates are at most $S$ in magnitude. Each column coordinate is at most $4S$, squared norm at most $32S^2$, and the sum of integer norms at most $2\beta S$ by the scalar sign bound applied separately to both coordinate lists in the cube. Thus signed 64-bit totals with the added errors suffice. The tangent numerators are at most $2^{119}$, and all products for scaled square roots fit signed 128-bit arithmetic. On the reference build the numbers of certified boxes summed over the 81 nodes were 1,533,264 for A, 1,929,402 for C and 2,207,024 for D. Subdivision counts may depend on the heuristic. Success at every node is what matters.

The remaining range $0<\lambda\le2^{-20}$ is handled by [an analytic estimate](small.md). At zero the statement is the scalar sign bound by convexity. This completes the reduction for every finite number of settings opposite the four.
