# A probability upper bound near the threshold

Use the [chain and event](model.md) with dimensionless time $`t=JT`$.
Write $`c=2/\pi`$, let $`q=\lceil(c+\rho)t\rceil`$, and denote the
success probability by $`P(q)`$. The estimate below is uniform in the
chain length, controls and ancilla. In particular it applies after
taking the supremum over all of them.

```math
\liminf_{\rho\downarrow0}\liminf_{t\to\infty}
\frac{\log(1/\rho)}{\rho^2t^2}
\log\frac1{P(q)}\ \ge\ \pi^2 .
```

The [lower bound](lower.md) gives the other direction. Here the key
is to spread the counting potential out during the evolution, then
sharpen it again before measuring.

## A moving counting potential

Fix $`0\lt\lambda\le 1/16`$ and set $`h=\lambda t`$. Use the
semicircle density and its distribution function

```math
p(y)=\frac2\pi\sqrt{(1-y^2)_+},
\qquad G(y)=\int_{-\infty}^y p(z)\,dz .
```

For $`0\le s\le t`$ and sites $`i=1,\ldots,2N`$, put

```math
\begin{aligned}
w^2&=h^2+\frac8\pi h\min(s,t-s),\\
x_i&=i-N-\tfrac12,\\
f_i(s)&=hG(x_i/w),\qquad F=\sum_i f_i n_i .
\end{aligned}
```

Take the positive square root for $`w=w(s)`$. We can assume
$`N\ge q`$, since otherwise the event is empty. The full transition
region fits inside the chain, since

```math
w_{\max}/t=\sqrt{\lambda^2+4\lambda/\pi}\lt c/2 .
```

Let $`F_{\rm in}`$ be the initial eigenvalue of $`F(0)`$, and
$`F_{\rm out}`$ the smallest eigenvalue of $`F(t)`$ on the event.
For the [tilted evolution bound](tilt.md), let $`A(s)`$ be the real
symmetric tridiagonal matrix with diagonal $`\dot f_i`$ and upper
off-diagonal $`\sinh(f_{i+1}-f_i)`$. The differences are nonnegative.
The norm estimate and projection onto the event give

```math
\tfrac12\log P(q)
\le F_{\rm in}-F_{\rm out}
+\int_0^t\mathrm{tr}\,(A(s)_+)\,ds .
```

To see the endpoint costs, define

```math
D(w)=h\sum_{x_i\gt0}\big[1-G(x_i/w)\big].
```

Symmetry gives $`F_{\rm in}=D(w(0))`$. At the final time the least
cost puts exactly $`q`$ particles on the nearest right sites and
the others on the leftmost sites. This follows by monotonicity of
$`G`$. Since $`q\gt w_{\max}`$, these left particles cost zero and
the chosen right sites include the whole right transition region.
Thus $`F_{\rm out}=hq-D(w(t))`$. A monotone Riemann sum gives

```math
\begin{aligned}
D(w)&=hw\int_0^1 y p(y)\,dy+O(h)\\
&=\frac{2hw}{3\pi}+O(h).
\end{aligned}
```

Both costs are $`O(h^2)`$ as $`t\to\infty`$ at fixed $`\lambda`$.
With only the expanding half of the construction continued to time
$`t`$, the final width would be of order $`\sqrt{ht}`$. Its loss
would be of order $`h\sqrt{ht}`$, larger than the
$`h^2\log(t/h)`$ scale as $`\lambda\downarrow0`$. Reversing that
one-sided choice gives the same loss at the initial end.

## Passing from the matrix to an integral

For a continuous space coordinate $`x`$, write

```math
y=x/w,\qquad g=\frac{h}{w}p(y),\qquad
v=-w'y,\qquad d=vg .
```

Here $`g`$ and $`d`$ are the space and time derivatives of
$`hG(x/w)`$. The time derivative is needed only away from $`s=t/2`$.
Define

```math
B(d,g)=\frac1\pi\int_0^\pi
[d+2\sinh(g)\cos k]_+\,dk .
```

For each fixed $`\lambda`$, uniformly in $`N\ge q`$ and on both
open time intervals,

```math
\mathrm{tr}\,(A(s)_+)
=\int_{\mathbb R}B(d,g)\,dx+O_\lambda(t^{3/4}).
```

Here are the details of the approximation. The variational identity

```math
\mathrm{tr}\,(A_+)
=\max_{0\le R\le I}\mathrm{tr}\,(RA)
```

bounds the change in the positive trace by the trace norm of a
perturbation, hence by the sum of absolute entry changes. Discard
zero rows and columns outside $`|x_i|\le w_{\max}+2`$. Split the
remaining interval into blocks of length $`L=\lfloor\sqrt t\rfloor`$,
allowing a shorter last block. Cutting the joining bonds costs
$`O(t/L+1)`$.

In the coordinate $`x/t`$, both $`g`$ and $`d`$ are uniformly
Hölder continuous of exponent $`1/2`$ at fixed $`\lambda`$.
Indeed $`w/t\ge\lambda`$, $`|w'|\le4/\pi`$, and both $`p(y)`$
and $`yp(y)`$ have that regularity, including at the support edges.
Each bond difference is the integral of $`g`$ over a unit interval.
Freezing the diagonal and off-diagonal to $`d`$ and $`\sinh g`$ at
one point of each block therefore costs
$`O_\lambda(t\sqrt{L/t})`$ in total.

For a frozen block of length $`\ell`$ the sine eigenvectors give
the eigenvalues

```math
d+2\sinh(g)\cos\frac{j\pi}{\ell+1},
\qquad 1\le j\le\ell .
```

Summing their positive parts yields $`\ell B(d,g)+O(1)`$ by
monotonicity in the angle and boundedness. Replacing these block
values by the spatial integral costs another
$`O_\lambda(t\sqrt{L/t})`$, since $`B`$ is Lipschitz over the
bounded range in use. This proves the matrix approximation. Its integrated error is
$`O_\lambda(t^{7/4})`$.

## The two contributions to the logarithm

On the support where $`g\gt0`$, put $`b=\sinh(g)`$ and
$`z=d/(2b)`$. We have $`g\le 2/\pi`$ and
$`|z|\le |w'|/2\le 2/\pi\lt1`$. Integrating up to
$`k=\pi/2+\arcsin z`$ gives

```math
B=\frac d2+\frac{2b}{\pi}
\left(\sqrt{1-z^2}+z\arcsin z\right).
```

The expression in parentheses is $`1+z^2/2+O(z^4)`$ uniformly
on this interval. Using $`b=g+g^3/6+O(g^5)`$ gives

```math
\begin{aligned}
B&=\frac d2+cg+\frac{g^3}{3\pi}
+\frac{g v^2}{4\pi}+E,\\
|E|&\le C(g^5+g v^4).
\end{aligned}
```

In fact the quadratic term is $`d^2/(4\pi b)`$ and replacing
$`b`$ by $`g`$ there costs $`O(g^3v^2)`$, absorbed in the stated
bound. Outside the support both sides vanish. Since
$`|w'|=4h/(\pi w)`$ on either half, we get

```math
\int_0^t\!\int_{\mathbb R}|E|\,dx\,ds
\le C\int_0^t\frac{h^5}{w^4}\,ds=O(h^2)
```

with an absolute constant. The odd term $`d/2`$ integrates to zero
in space and $`\int g\,dx=h`$. The moments
$`\int p^3=3/\pi^2`$ and $`\int y^2p=1/4`$ give

```math
\begin{aligned}
\int_{\mathbb R}\frac{g^3}{3\pi}\,dx
&=\frac{h^3}{\pi^3w^2},\\
\int_{\mathbb R}\frac{gv^2}{4\pi}\,dx
&=\frac{h(w')^2}{16\pi}
=\frac{h^3}{\pi^3w^2}.
\end{aligned}
```

The width was chosen to balance these two costs. The semicircle
also has a simple explanation. At this width and speed, replacing
$`p`$ by any probability density $`a`$ makes the sum of the two
space integrals equal to $`h^3/w^2`$ times

```math
\int_{\mathbb R}\left(\frac{a^3}{3\pi}
+\frac{4y^2a}{\pi^3}\right)\,dy .
```

The integrand is convex in $`a\ge0`$. At $`a=p(y)`$ its derivative
is $`4/\pi^3`$ on $`[-1,1]`$ and at least that large outside.
The tangent inequality and equal masses therefore give the minimum
at $`p`$.

For this choice the sum of the two costs on the first half is

```math
\int_0^{t/2}\frac{2h^3}{\pi^3w^2}\,ds
=\frac{h^2}{4\pi^2}
\log\left(1+\frac{4t}{\pi h}\right).
```

The contracting half contributes the same amount. Combining both
halves with the norm, matrix and endpoint estimates yields

```math
\begin{aligned}
\tfrac12\log P(q)
&\le -h(q-ct)+\frac{h^2}{2\pi^2}\log(t/h)\\
&\quad +O(h^2)+O_\lambda(t^{7/4}).
\end{aligned}
```

## Taking the limits

First divide by $`t^2`$ and send $`t\to\infty`$ with
$`\rho,\lambda`$ fixed. For some absolute $`C`$,

```math
\liminf_{t\to\infty}\frac{-\log P(q)}{t^2}
\ge 2\lambda\rho
-\frac{\lambda^2}{\pi^2}\log(1/\lambda)-C\lambda^2 .
```

For small $`\rho`$ choose $`\lambda=\pi^2\rho/\log(1/\rho)`$.
Then $`\log(1/\lambda)\sim\log(1/\rho)`$, and the right side is
$`(\pi^2+o(1))\rho^2/\log(1/\rho)`$. This proves the claimed ordered
limit bound. The block estimate was only needed for each fixed
$`\lambda`$ and makes no uniform claim for a shrinking excess
$`\rho=\rho(t)`$.
