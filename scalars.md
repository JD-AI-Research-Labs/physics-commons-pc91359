### Two sharp scalar bounds

Suppose $0\le z,p\le1$, $a^2=z(2-z)$, $b^2=p(2-p)$. Then
$$
\frac{(a-b)^2}{2(2+z-p)}+\frac{(a+b)^2}{2(4-z-p)}-p\le\frac13,
\qquad
\frac{(a-b)^2}{2(2-z+p)}+\frac{(a+b)^2}{2(z+p)}+p\le\frac{13}6 .
$$
The second expression requires $z+p>0$.

Set $x=1-z$. Take $y=1-p$ for the first bound and $y=p-1$ for the second. Combining the fractions and bounding the cross term by its absolute value bounds the two expressions by $H-1$ and $H+1$, respectively, where
$$
 H=y+\frac{(2+y)(2-x^2-y^2)+2x|ab|}{(2+y)^2-x^2}.
$$
The denominator is positive in each stated domain. For a proposed bound $C$, set
$$
 L=(2+y)[C(2+y)-2-2y],\qquad R=L+2+2y-C.
$$
Then
$$
 ((2+y)^2-x^2)(C-H)=L(1-x^2)+Rx^2-2x|ab|.
$$
It suffices by AM–GM that $L,R\ge0$ and $LR\ge1-y^2$, since $|ab|^2=(1-x^2)(1-y^2)$.

* For $0\le y\le1$, take $C=4/3$. Then $L=2(2+y)(1-y)/3$ and $R=2(1+y)(3-y)/3$. Their product is $4(1-y^2)(2+y)(3-y)/9\ge1-y^2$.
* For $-1\le y\le0$, take $C=7/6$. Then $L=(2+y)(2-5y)/6$ and $R=(1+y)(9-5y)/6$. Directly,
$$
 LR-(1-y^2)=\frac{-y(1+y)(56+5y-25y^2)}{36}\ge0.
$$

The first bound is attained at $(z,p)=(1,0)$. The second is attained at $(z,p)=(1-2/\sqrt{13},1)$ with $a,b$ of the same sign.
