# Thirty milestones in quantum transport

The left half of a chain starts full. The right half starts empty. How often can a measurement on the right find more particles than a perfectly timed mirror would deliver?

The first ten milestones build the physical model and the spectral tools. The remaining twenty connect two different arguments. A bound must cover every allowed controller, while a single chain can show that the bound is sharp. The [guide to Kay's review](KAY_BRIDGE.md) gives a starting point for the spin and fermion calculations.

## Background and preliminaries

### M01 · What can move on one bond?

Each site holds zero or one particle. Only the pair $`10`$ can hop right, producing $`01`$. This [occupation rule](../science/model.md) explains why the initially filled region must develop holes before most particles can move.

### M02 · Which part of the Hamiltonian costs time?

From M01, distinguish a change of occupation from a change of the neutral controller. The [model](../science/model.md) caps each allowed hopping block by $`J`$ in operator norm. A diagonal block may rotate the controller without transporting charge. The dimensionless time is $`t=JT`$.

### M03 · What does a measurement at the end count?

With M01–M02, conservation identifies the right population with net transfer across the cut. Backtracking cancels. The [success event](../science/model.md) counts every outcome with at least $`q`$ particles on the right, even when their positions differ.

### M04 · How does an exchange chain become a matrix?

Restrict the hop in M01 to one excitation. The position basis gives a tridiagonal matrix with the physical couplings on adjacent entries. [Kay's single-excitation calculation](KAY_BRIDGE.md) fixes the factor of two needed to compare rotation angles with the cap in M02.

### M05 · How can a rotation reverse a path?

In M04, choose hopping strengths proportional to the transverse spin matrix elements. Opposite magnetic weights then correspond to reflected positions. A half-turn implements the [mirror](../science/mirror.md), giving a concrete time scale for transport.

### M06 · Why can several particles share the path?

Combine M01 and M04. An ordered list of occupied sites represents an exterior product. A nearest-neighbor hop into a vacancy preserves this order, while a repeated site gives zero. This is the [free-chain correspondence](KAY_BRIDGE.md) used in both proofs.

### M07 · How do amplitudes combine?

M06 turns the amplitude between two occupied sets into a minor of the one-particle propagator for free hopping. Its squared modulus gives the [configuration probability](../science/lower.md). The determinant keeps interference between the different assignments of initial and final positions.

### M08 · Which modes can grow together?

In the exterior product of M06, the generator adds single-particle eigenvalues from distinct modes. The largest sum at fixed particle number is bounded by the sum of all positive eigenvalues. This [spectral estimate](../science/tilt.md) survives even when the number of positive modes changes.

### M09 · How can a norm bound a probability?

For the event in M03, assign a high positive weight to successful configurations. Their combined squared norm after weighting is at least the original probability times the smallest squared weight on the event. This [projection argument](../science/tilt.md) explains the factor two when passing from log amplitude to log probability.

### M10 · What would establish an optimal current?

Combine M02–M03 and M05–M09. A protocol supplies a lower bound on $`P_N(q,t)`$, the best success probability on $`2N`$ sites. A controller-independent estimate supplies an upper bound. Compare them for the same [size, time and event](../science/model.md), distinguishing a fixed fractional time saving from a small excess current.

## Narrative and innovation

### M11 · How does a weight change one hop?

Following M09, multiply a configuration's amplitude by $`e^F`$ with $`F=\sum_i f_i n_i`$. A hop changes the exponent by a difference of adjacent weights. The forward and reverse factors combine into a hyperbolic sine in the [norm growth calculation](../science/tilt.md).

### M12 · Where do the interactions go?

Apply M02 to the weighted amplitudes of M11. A Hermitian block at fixed occupation contributes zero to norm growth. Bounding each remaining pairing by the product of controller-vector norms produces a [scalar comparison](../science/tilt.md) that allows occupation-dependent hopping.

### M13 · Why does a free spectrum constrain an interacting chain?

Combine M08 and M12. The comparison matrix acts by adjacent exclusion hops and a diagonal term from changing weights. Its [one-particle spectrum](../science/tilt.md) bounds the growth even for an interacting physical generator. This is where the controller disappears from the estimate.

### M14 · What does a successful run force at neighboring cuts?

M03 fixes the central count. Moving the cut by one site changes the net count by at most one. Summing across a [band of cuts](../science/tilt.md) converts the single measurement into a lower bound on the change of a linear ramp from M11.

### M15 · Where does the factor two over pi come from?

Use a constant slope on the band in M14. The matrix in M13 has sine modes there. Their positive cosine contributions average to $`2/\pi`$ after the hopping factor is included. This [mode sum](../science/tilt.md) identifies the candidate current.

### M16 · Why is a fixed time saving so costly?

With M09 and M14–M15, take a band width proportional to $`q`$ and a sufficiently small slope for the chosen saving. The reward for displacement exceeds the spectral growth by order $`q^2`$. The [early-arrival bound](../science/tilt.md) therefore applies even to rare successful runs.

### M17 · Can a finite chain achieve the proposed speed?

Apply M05–M06 to the central $`2q`$ sites. The two packed configurations have extreme weights $`\pm q^2/2`$. Their [rotation probability](../science/mirror.md) reaches one at $`t=\pi q/2`$ and matches the quadratic logarithmic scale of M16 at any fixed earlier fraction.

### M18 · How far does this optimality extend?

M16–M17 determine a sustained rate. The [two-site and four-site examples](../science/mirror.md) separate that rate from a momentary current and from the best finite-time probability. Those distinctions explain why the small-excess question needs another comparison.

### M19 · Why vary the ramp width?

Keep the total height $`h`$ of M11 fixed. A wider ramp reduces local slopes but makes the count less precise at the endpoints. The [moving potential](../science/upper.md) broadens in the interior of the evolution and narrows again before measurement.

### M20 · Why do both ends of time matter?

For M19, the initial occupied sites already carry weight and the final event can place particles near the cut. Both corrections scale as height times endpoint width. The [endpoint estimates](../science/upper.md) show why leaving either end broad loses the sharp coefficient.

### M21 · How can an inhomogeneous spectrum be summed?

Use M13 and M15 locally on the ramp of M19. Cut it into blocks, freeze the coefficients, and bound the change in the positive trace by a trace norm. The [block estimate](../science/upper.md) controls the integrated error at fixed height-to-time ratio.

### M22 · What determines the shape of the ramp?

The [local spectral integral](../science/upper.md) from M21 charges both a cubic power of the spatial slope and a quadratic cost for moving the profile. A semicircle density and a width squared linear in elapsed time balance these contributions on each half.

### M23 · How does the logarithm enter the upper bound?

With M20–M22, integrating the inverse squared width gives a logarithm. Set $`h=\lambda t`$, take large time at fixed positive excess $`\rho`$, then study small $`\rho`$. The [optimized estimate](../science/upper.md) bounds the probability from above and its negative logarithm from below.

### M24 · Which experiment can test the coefficient?

M17 offers an exact mirror. Run a larger mirror for half a transfer on $`2n`$ sites with $`n=\lfloor4t/\pi\rfloor`$. The [balanced rotation](../science/lower.md) produces many possible final sets, any one of which could witness the probability required by M23.

### M25 · Why do spacings control the probabilities?

At the time in M24, the single-particle matrix involves polynomials of consecutive degrees. Their determinant in M07 becomes a Vandermonde product. The [exact probability law](../science/lower.md) then pairs the spacings of occupied sites with those of empty sites.

### M26 · Which configuration supplies a useful reference?

The alternating set in M25 has probability $`2^{-n}`$, so its log cost disappears on the scale $`n^2`$. Centering occupations at one half converts probability ratios into a [quadratic sum of logarithmic distances](../science/lower.md).

### M27 · Can a continuous density describe an actual set?

Round cumulative mass down so that each cell in M26 receives zero or one particle. Cutting off the logarithm at the lattice spacing bounds the [rounding error](../science/lower.md). This makes the continuous calculation a guarantee for one physical outcome.

### M28 · How can one distribute the excess particles?

M27 allows a half-filled profile with an odd perturbation inversely proportional to distance outside a small central interval. Each doubling of distance contributes equal excess mass. The [count estimate](../science/lower.md) leaves enough margin for integer rounding.

### M29 · What does that single outcome cost?

Reflect the two halves of M28 in the logarithmic integral from M26. The resulting [odd-power series](../science/lower.md) bounds the cost with coefficient $`\pi^2`$. Since this outcome already succeeds, the same upper bound on cost holds for the entire event.

### M30 · What survives optimization over controllers?

M16–M18 fix the sustained current at $`2J/\pi`$. M23 and M29 squeeze the leading negative log probability to $`\pi^2\rho^2t^2/\log(1/\rho)`$ in the [ordered limits](../science/model.md), with room for the active chain of M24. The agreement identifies a feature of free transport that persists under interacting control. A simultaneous shrinking-excess limit remains a separate question.

[Return to the main result](../README.md)
