# A lower bound from half of a mirror transfer

A single final configuration gives the sharp leading cost near the speed
$`2/\pi`$. We construct it by rounding a density. Beyond a short interval
around the cut, the excess density on the right falls inversely with
distance. Each doubling of distance then contributes the same excess mass.

Use the [model](model.md) with $`t=JT`$ and define

```math
n=\lfloor 4t/\pi\rfloor,\qquad
q=\lceil(2/\pi+\rho)t\rceil.
```

For $`N\ge n`$, activate only the central $`2n`$ sites. Run the
[mirror chain](mirror.md) with hopping $`J\sqrt{j(2n-j)}/n`$ on active
bond $`j`$ for dimensionless time $`\pi n/4`$, then set all hoppings to
zero. The other sites keep their initial occupations. Let $`p(t,\rho)`$ be
this protocol's probability of seeing at least $`q`$ particles on the
right.

For each sufficiently small fixed $`0\lt\rho`$, we prove

```math
\limsup_{t\to\infty}\frac{-\log p(t,\rho)}{t^2}
\le \frac{\pi^2(1+\rho)^2\rho^2}{\log(1/\rho)}.
```

Thus the coefficient in the [upper bound on probability](upper.md) is
attained as $`\rho\downarrow0`$ after the large-time limit.

## The exact configuration law

Number the active sites from $`0`$ to $`M=2n-1`$. The initial occupied set
is $`B=\{0,\ldots,n-1\}`$. For a set $`S`$ of $`n`$ sites let $`P_n(S)`$
denote its final probability, and write

```math
\Delta(S)=\prod_{i,j\in S,\ i\lt j}(j-i).
```

The spin representation of the
[Albanese–Christandl–Datta–Ekert chain](https://arxiv.org/abs/quant-ph/0405029)
realizes the one-particle propagator as the symmetric tensor power of
$`(I-\mathrm i X)/\sqrt2`$ on $`M`$ qubits, with $`X`$ the bit flip.
Indeed, the sum of the flips has matrix element $`\sqrt{j(M+1-j)}`$
between the normalized symmetric states of weights $`j-1`$ and $`j`$.

For $`0\le k\le M`$, define the degree-$`k`$ polynomial

```math
K_k(i)=[z^k](1-z)^i(1+z)^{M-i}.
```

For output weight $`i`$ and input weight $`k`$, each common one in an
input and output string contributes a minus sign after extracting the
phase $`(-\mathrm i)^{i+k}`$. Summing over input strings gives

```math
U_{ik}=2^{-M/2}(-\mathrm i)^{i+k}
\sqrt{\frac{\binom Mi}{\binom Mk}}\,K_k(i).
```

Expanding $`(1+z)^M(1-2z/(1+z))^i`$ gives leading coefficient
$`(-2)^k/k!`$ in $`i`$. On an open path a hop into an empty neighbor
preserves the order of occupied sites. Consequently the exterior-power
propagator has the same hopping signs as the hard-core chain, and
$`P_n(S)=|\det U_{S,B}|^2`$. Taking the polynomial determinant gives

```math
P_n(S)\propto\Delta(S)^2\prod_{i\in S}\binom Mi.
```

This is the symmetric Krawtchouk ensemble in
[Johansson, §2.2, Eq. (2.4)](https://arxiv.org/abs/math/0011250), written
on sets.

For each $`i`$, the product of distances to all other sites is
$`i!(M-i)!`$. Multiplying over $`i\in S`$ counts occupied pairs twice and
occupied–empty pairs once. Cancelling the occupied pairs leaves the
reciprocal product of occupied–empty distances, proportional to
$`\Delta(S)\Delta(S^c)`$. At $`S=B`$, the binomial factors in the rows and
columns cancel. Since $`\Delta(B)=\prod_{k=0}^{n-1} k!`$, the determinant
has modulus

```math
2^{-Mn/2}\Delta(B)\prod_{k=0}^{n-1}\frac{2^k}{k!}
=2^{-n^2/2}.
```

Since $`\Delta(B^c)=\Delta(B)`$, the normalized law is

```math
P_n(S)=2^{-n^2}
\frac{\Delta(S)\Delta(S^c)}{\Delta(B)^2}.
```

In the alternating set $`A=\{0,2,\ldots,2n-2\}`$ and its complement, all
spacings double relative to $`B`$. Hence $`P_n(A)=2^{-n}`$.

## From occupations to a logarithmic integral

Let $`x_i=-1+(i+1/2)/n`$ and $`d_i=\mathbf1_S(i)-1/2`$. Define

```math
Q_n(S)=\frac1{n^2}\sum_{i\ne j}
d_i d_j\log|x_i-x_j|.
```

The indicator that two sites have equal occupations is $`1/2+2d_i d_j`$.
The number of such pairs is fixed, so the change of length scale cancels
in a probability ratio. The sum in $`Q_n`$ counts both orders, giving
exactly

```math
\log P_n(S)=-n\log2+n^2[Q_n(S)-Q_n(A)].
```

Take a density $`0\le f\le1`$ of integral one on $`[-1,1]`$. Set
$`g=f-1/2`$. Round the cumulative mass of $`f`$ down at cell boundaries by
setting

```math
b_j=\left\lfloor n\int_{-1}^{-1+j/n} f(x)\,dx
\right\rfloor,\quad 0\le j\le2n.
```

Occupy site $`i`$ when $`b_{i+1}-b_i=1`$. Every increment is zero or one
and $`b_{2n}=n`$. We claim that the resulting set $`S`$ satisfies

```math
Q_n(S)=Q(g)+O(\log(2n)/n),
```

where the integral is over $`[-1,1]^2`$ and

```math
Q(g)=\iint g(x)g(y)\log|x-y|\,dx\,dy.
```

To see this, compare $`\mu=n^{-1}\sum_i d_i\delta_{x_i}`$ with
$`\nu=g(x)\,dx`$. Both have mass zero and total variation at most one.
Their cumulative masses differ by at most $`1/n`$ at cell boundaries and
by at most $`2/n`$ everywhere. The same bounds hold for $`A`$ with
$`g=0`$.

Replace the kernel by $`\log\max\{|x-y|,1/n\}`$. Its variation in either
variable is at most $`2\log(2n)`$. Integrating by parts against
$`\mu-\nu`$ in one variable at a time therefore gives an error
$`O(\log(2n)/n)`$ in replacing both measures. On the lattice only the
diagonal needs correction, of magnitude $`(\log n)/(2n)`$. In the integral
the error is $`O(1/n)`$ since $`|g|\le1/2`$ and
$`\int_0^{1/n}\log(1/(nr))\,dr=1/n`$. This proves the claim, including
$`Q_n(A)=O(\log(2n)/n)`$. In particular,

```math
\log P_n(S)=n^2 Q(g)+O(n\log(2n)).
```

## A profile with the required excess

Put $`L=\log(1/\rho)`$ and choose

```math
a=\frac{\pi(1+\rho)\rho}{4L},\qquad
g(x)=
\begin{cases}
a/x & \rho\le |x|\le1,\\
0 & |x|\lt\rho.
\end{cases}
```

Oddness gives $`\int g=0`$, and $`a/\rho\to0`$ ensures
$`0\le f=1/2+g\le1`$ for small $`\rho`$. The rounded set contains exactly

```math
n-b_n=\lceil n/2+naL\rceil
```

particles on the right. Before rounding, this count exceeds
$`(2/\pi+\rho)t`$ by $`\rho^2t+O(1)`$ because $`n=4t/\pi+O(1)`$. Thus
$`p(t,\rho)\ge P_n(S)`$ for all sufficiently large $`t`$ at fixed
$`\rho`$.

Reflecting the negative half of the integral and using symmetry in $`x,y`$
gives

```math
-Q(g)=4a^2\int_\rho^1\frac{dx}{x}
\int_\rho^x\log\frac{x+y}{x-y}\,\frac{dy}{y}.
```

Substitute $`u=y/x`$ and extend the inner integral down to zero. The
positive power series gives

```math
\int_0^1\log\frac{1+u}{1-u}\,\frac{du}{u}
=2\sum_{k\ge0}\frac1{(2k+1)^2}
=\frac{\pi^2}{4}.
```

Hence $`-Q(g)\le\pi^2 a^2 L`$. Inserting this in the single-configuration
estimate yields

```math
-\log p(t,\rho)\le n^2\pi^2 a^2 L+O(n\log(2n)).
```

Divide by $`t^2`$ and use $`n/t\to4/\pi`$ to obtain the stated bound.
