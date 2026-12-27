# From an interacting chain to a one-particle bound

The [model](model.md) permits a different hopping block for every
configuration. Diagonalizing the physical Hamiltonian would generally
involve all $`\binom{2N}{N}`$ occupations and their ancilla states.
A comparison of norm growth only needs a matrix of size $`2N`$.

## Weighted evolution

Write $`s`$ for dimensionless time. For real, continuous, piecewise
smooth site weights define

```math
F(s)=\sum_i f_i(s)n_i,\qquad
\phi(s)=e^{F(s)}\psi(s).
```

The initial and final weights can differ. The generator of the weighted
state is $`D=\dot F-\mathrm i e^F H e^{-F}`$, with the dimensionless
hopping cap one. Its Hermitian part controls the logarithmic derivative
of the norm. Put $`F_X=\sum_{i\in X}f_i`$. Directly,

```math
\begin{aligned}
B&=(D+D^\dagger)/2,\\
B_{XX}&=\dot F_X I,\\
B_{XY}&=-\mathrm i\sinh(F_X-F_Y) H_{XY}
\quad(X\ne Y).
\end{aligned}
```

The diagonal Hamiltonian cancels. Let $`u_X=\|\phi_X\|`$ be the
norm of the ancilla vector at occupation $`X`$. Each off-diagonal
quadratic form is bounded in absolute value by
$`u_X u_Y\sinh|f_{i+1}-f_i|`$ on the exchanged bond. Thus the
quadratic form of $`B`$ is bounded above by that of a real scalar
matrix on $`u`$, with the same diagonal rates and those positive hops.
This comparison also works for a mixed input by purification.

Let $`A`$ be the real symmetric tridiagonal matrix

```math
A_{ii}=\dot f_i,\qquad
A_{i,i+1}=\sinh|f_{i+1}-f_i|.
```

On the antisymmetric $`N`$-particle space, sum the action of $`A`$
on each factor. In the basis of ordered occupied sites this is exactly
the scalar comparison matrix. A hop to an occupied site vanishes, and
an adjacent allowed hop preserves the ordering of all factors. This
step uses the open path.

In an eigenbasis of $`A`$ the sum has eigenvalues obtained by adding
$`N`$ distinct eigenmode energies. Its largest eigenvalue is the sum
of the $`N`$ largest, bounded by the sum of all positive eigenvalues
$`\mathrm{tr}(A_+)`$. The comparison is on the weighted generator.
The actual state need never be a Slater determinant.

Let $`F_{\rm in}`$ denote the initial configuration weight and
$`F_{\rm out}`$ the least terminal weight among successful outcomes.
From $`\|\phi(t)\|\ge e^{F_{\rm out}}\sqrt{P(q)}`$ and
$`\|\phi(0)\|=e^{F_{\rm in}}`$, integration yields

```math
\frac12\log P(q)\le F_{\rm in}-F_{\rm out}
+\int_0^t\mathrm{tr}(A(s)_+)\,ds .
```

Here $`P(q)`$ is the success probability of any allowed protocol.
This is a time-dependent form of exponential weighting. The
[related work](../references/RELATED_WORK.md) explains its connection
to geometric tilting.

## A static ramp gives a finite bound

Use $`m=2r+1`$ consecutive bonds centered at the cut, with
$`0\le r\lt q`$. Set the weight increment to $`a>0`$ on these bonds
and zero elsewhere. Equivalently $`F`$ is $`a`$ times the sum over
the selected cuts of the particle count strictly to their right.

On success, the gain across the cut displaced by $`k`$ sites from
the middle is at least $`q-|k|`$. For a cut to the right, at most
$`k`$ transferred particles can be skipped. For a cut to the left,
at most $`|k|`$ particles were already present in the extra segment.
Consequently

```math
F_{\rm out}-F_{\rm in}\ge a[mq-r(r+1)].
```

The active part of $`A`$ is a path on $`m+1`$ sites with constant
hopping $`\sinh a`$. For unit hopping, its sine modes have energies
$`2\cos(j\pi/(m+2))`$, with $`1\le j\le m+1`$. Summing the positive
half by the finite cosine sum gives

```math
S_m=\csc\frac{\pi}{2(m+2)}-1
=\frac{2m}{\pi}+O(1).
```

Thus every control satisfies the finite inequality

```math
\begin{aligned}
\log P_N(q,t)
&\le -2a[mq-r(r+1)]\\
&\quad +2tS_m\sinh a .
\end{aligned}
```

A single bond gives $`S_1=1`$. Averaging over many bonds exposes the
smaller factor $`2/\pi`$, the mean contribution per bond of the
positive band.

## Fixed fractional time saving

Take $`t=(1-\delta)\pi q/2`$. Choose odd $`m`$ with
$`m/q\to\delta`$ and divide the bound by $`2amq`$. Its limiting
right side is

```math
-1+\frac{\delta}{4}+(1-\delta)\frac{\sinh a}{a}.
```

As $`a\downarrow0`$ this tends to $`-3\delta/4`$. Fix a sufficiently
small positive $`a`$ depending only on $`\delta`$. The resulting
exponential suppression in $`q^2`$ is uniform in $`N\ge q`$.

The [mirror](mirror.md) matches the scale. For the sharp leading
constant as the current excess vanishes, the
[moving ramp](upper.md) uses different weights during the evolution.
