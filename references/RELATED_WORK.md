# What earlier transport bounds establish

[The two theorems](../science/model.md) concern a final count across
a single cut. Three other questions are close enough to invite a
comparison.

## How fast can a particle travel?

[Faupin, Lemm, Sigal and Zhang](https://arxiv.org/abs/2503.19788)
prove macroscopic suppression of supersonic transport for interacting
quantum gases. Their geometric exponential tilt motivates the
[weighted evolution](../science/tilt.md). In their Theorem 1 the
suppression depends on the separation of regions. For two adjacent
halves the separation is one. Equation (8) then gives no useful
suppression at times proportional to the number of particles.

For example, even if all particles must go from one half into the other,
the best small-tilt velocity in their one-dimensional uniform model
is $`2J`$ sites per unit time. The present $`2J/\pi`$ counts particles
per unit time. The [static ramp](../science/tilt.md) uses exclusion to
sum the allowed mode contributions across consecutive cuts. The
[moving ramp](../science/upper.md) retains the cost of changing this
weight in time. It also allows controller-dependent hopping blocks.

## How fast can an engineered chain mirror a state?

[Albanese, Christandl, Datta and Ekert](https://arxiv.org/abs/quant-ph/0405029)
give the mirror inversion and its spin representation. [Yung](https://arxiv.org/abs/quant-ph/0603179)
studies the optimal time for perfect end-to-end state transfer in a
static chain. [Kay's review](https://arxiv.org/abs/0903.4274v3) explains
the multiple-excitation dynamics. We use these established ideas in
the [attaining construction](../science/mirror.md).

Our event accepts every set with enough particles on the right. There
is no prescribed routing of quantum states, and a successful run can
leave holes anywhere. The upper bound must also cover controls with no
fixed one-particle spectrum. Perfect transfer in a static chain does
not answer that optimization.

## How often does a free chain exceed its mean current?

[Moriya, Nagao and Sasamoto](https://arxiv.org/abs/1901.07228)
study a domain wall in the homogeneous XX chain. Their Bessel-kernel
and Coulomb-gas analysis gives the quadratic large-deviation scale and
the logarithmic behavior near the mean. In their hopping convention
the mean grows as time divided by $`\pi`$. Their time variable corresponds
to $`2JT`$ here. See Sections 2, 5 and 6, especially Eqs. (5.17) and
(6.11).

The distinction is the optimization over interacting controls. The
upper bound here starts from the allowed configuration moves and
does not assume free evolution. To match it, the [lower bound](../science/lower.md)
uses a different finite chain. Its half-rotation produces the discrete
Krawtchouk ensemble of [Johansson, Section 2.2](https://arxiv.org/abs/math/0011250).
We derive the occupation law directly and bound the probability of
one rounded excess profile. This gives the sharp leading cost without
assuming a full rate function for the controlled chain.

[Bibliographic entries](references.bib) · [Main result](../README.md)
