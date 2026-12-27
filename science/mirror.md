# A chain that reaches the speed limit

Use just the central $`2q`$ sites of the [domain wall](model.md).
Isolate them by setting the couplings to the rest of the chain to zero.
For bonds $`j=1,\ldots,2q-1`$ in this segment set the physical
exchange amplitudes to

```math
J_j=\frac{J}{q}\sqrt{j(2q-j)}.
```

The largest is $`J_q=J`$. No ancilla, field or changing couplings are
needed during the transfer. The site occupations are read at the end.
The construction uses the [Krawtchouk mirror](../references/RELATED_WORK.md).

## A spin rotation for the entire wall

For one particle the dimensionless Hamiltonian equals $`2S_x/q`$
in spin $`q-1/2`$. In increasing order of $`S_z`$ the raising
matrix elements are $`\sqrt{j(2q-j)}`$, giving precisely the required
hops.

Lift all three spin generators to the antisymmetric $`q`$-particle
space by summing over the factors. The lifted generators still obey
the angular momentum commutation relations. The same order-preserving
hop argument as in the [comparison proof](tilt.md) identifies the lifted
Hamiltonian with the physical exchange chain on this sector.

The occupied left half is the unique lowest total weight. Its value is

```math
\sum_{j=0}^{q-1}(-q+1/2+j)=-q^2/2 .
```

The right half is the unique highest, of weight $`q^2/2`$. In the
decomposition into spins, no larger spin can occur, and exactly one
spin $`q^2/2`$ contains these two vectors. Rotation by $`2t/q`$ about
the $`x`$ axis connects them. Representing that spin by the symmetric
power of $`q^2`$ spin halves, every factor must flip. Hence

```math
\Pr(Q\ge q)=\sin^{2q^2}(t/q).
```

At $`t=\pi q/2`$ the transfer is certain. At the fixed fractional
saving of Theorem 1 this probability is
$`\cos^{2q^2}(\pi\delta/2)`$, proving the matching order.

With more available sites, a different use of the same couplings gives
the [sharp near-threshold probability](lower.md). There the rotation
goes only halfway and many configurations count as successes.

## Two limits on what the result says

**Instantaneous current.** On two sites starting in $`|10\rangle`$,
the expected right count is $`\sin^2(JT)`$. Its derivative reaches
$`J`$, above the asymptotic throughput. A large transfer must replenish
the bond as well as move the particle across it.

**Early success.** With four sites, $`1100`$ can become $`0011`$ by
four hops. Bond 2 must act first and last, while bonds 1 and 3 can
act in either order between them. With dimensionless amplitudes
$`b_j=J_j/J`$, the leading transition amplitude is

```math
\frac{t^4}{12}b_1 b_2^2 b_3+O(t^6).
```

The next possible length is six since each hop changes the parity of
the sum of occupied positions. All three amplitudes equal to one give
$`t^4/12`$ at leading order, exceeding the mirror's $`t^4/16`$.
Thus the construction that attains the sustained current can lose at
a particular early time.
