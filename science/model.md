# What counts as transport?

Consider an open chain of $`2N`$ sites. Initially sites $`1,\ldots,N`$
are full and the rest empty. Each site has room for one particle.
At physical time $`T`$ count the particles on the right,

```math
Q=\sum_{j=N+1}^{2N} n_j .
```

Since the chain is closed, this measures net transfer through the central
bond. One particle crossing and then returning contributes zero. We ask
for the greatest probability of seeing at least $`q`$ particles, where
$`1\le q\le N`$. Each trial counts, including every unsuccessful one.

## Allowed controls

Set $`\hbar=1`$. Label states by occupied subsets $`X`$ of size $`N`$.
At every configuration attach the same arbitrary finite-dimensional
ancilla. It carries no particles. The initial configuration is fixed,
and the initial ancilla state is arbitrary. Evolution is unitary with a
piecewise continuous Hermitian Hamiltonian.

* Each diagonal block $`H_{XX}(T)`$ is unrestricted. It can include
  occupation-dependent energies, many-body interactions and control of
  the ancilla.
* An off-diagonal block can be nonzero only if $`X,Y`$ differ by a
  single exchange of a particle and an adjacent vacancy. The **total**
  block for that edge obeys $`\|H_{XY}(T)\|\le J`$ in operator norm,
  for a fixed $`J>0`$. Its phase and action can depend on the entire
  configuration and on time. All bonds can be active together.

There is no source, drain, longer hop, simultaneous two-particle matrix
element or conditioning on a selected measurement record. The full
control model includes the ordinary nearest-neighbor XX chain and allows
nonlocal conditioning of its allowed moves. Spatial locality is imposed
on the movement of charge.

Use dimensionless time $`t=JT`$ and divide the Hamiltonian by $`J`$.
Write $`P_N(q,t)`$ for the supremum of the success probability over
these controls and ancillas, and $`P_*(q,t)`$ for its supremum over
$`N\ge q`$ as well. All logarithms are natural.

## Theorem 1. A sharp sustained current

For every $`N\ge q`$, success is certain by time $`t=\pi q/2`$.
Fix $`0\lt\delta\lt1`$ and shorten this time to
$`t=(1-\delta)\pi q/2`$. There are positive constants depending only
on $`\delta`$ such that, for all sufficiently large $`q`$,

```math
e^{-C_\delta q^2}\le P_N(q,t)\le e^{-c_\delta q^2}.
```

Thus the earliest time for any fixed success target in $`(0,1]`$,
divided by $`q`$, tends to $`\pi/2`$ in these units. In physical units
the sustainable rate is $`2J/\pi`$. Slower protocols can always idle.
The [spectral bound](tilt.md) proves the upper estimate even for
interacting controls. The [mirror](mirror.md) proves the lower estimate
and the certainty statement using only time-independent exchange.

## Theorem 2. Just above the limit

Set $`q=\lceil(2/\pi+\rho)t\rceil`$ and take $`0\lt\rho\lt1`$.
For a probability $`P`$ at this threshold define the scaled cost

```math
R(t,\rho)=\frac{\log(1/\rho)}{\rho^2t^2}
\log\frac1P .
```

Take $`P=P_*(q,t)`$. The same statement holds with $`P=P_N(q,t)`$
for any family of lengths satisfying $`N\ge\lfloor4t/\pi\rfloor`$
for all sufficiently large $`t`$ at each sufficiently small fixed excess.

```math
\begin{aligned}
\lim_{\rho\downarrow0}\liminf_{t\to\infty}R(t,\rho)&=\pi^2,\\
\lim_{\rho\downarrow0}\limsup_{t\to\infty}R(t,\rho)&=\pi^2.
\end{aligned}
```

**Proof.** The [moving counting potential](upper.md) bounds probability
from above uniformly in the available length. This gives a lower bound
of $`\pi^2`$ on the outer lower limit of the cost. The
[half-rotation](lower.md) achieves the reverse bound on the outer upper
limit with the stated number of sites. Squeezing gives both equalities.

The two time limits are written separately because existence of a rate
function at each fixed excess is unnecessary. Taking the excess to zero
with time would require control of different error terms. Theorem 2
does not determine that regime or the cost when the chain is barely
long enough to hold the requested transfer.

## Physical interpretation

A single hop can be fast. A large transfer also requires holes to move
away on the left and particles to clear the right. The exclusion rule
limits how many modes can carry that flow at once. The sharp coefficient
comes from summing the positive part of a one-dimensional band. In the
rare event calculation, spreading the counting potential reduces its
gradient cost, while changing its width costs norm growth. The two
costs balance over both ends of the evolution. A fixed, noninteracting
chain realizes the same leading probability by spreading the excess
over many distance scales.

See the [comparison with earlier results](../references/RELATED_WORK.md)
for the distinction between a current through one cut and a propagation
speed over distance.
