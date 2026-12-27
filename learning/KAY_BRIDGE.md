# From perfect state transfer to a current limit

Suppose a four-site chain starts in $`1100`$. Perfect mirror transfer sends it to $`0011`$. A less demanding experiment asks whether **at least one** particle reaches the right half by the observation time. Five of the six two-particle configurations qualify. An endpoint amplitude alone cannot answer this counting question.

## Where to enter the review

Alastair Kay, [*A Review of Perfect, Efficient, State Transfer and its Application as a Constructive Tool*](https://arxiv.org/abs/0903.4274v3), arXiv:0903.4274v3.

* **Section 2**, especially Eq. (6) and the discussion of transfer time, shows how a fixed chain realizes a spin rotation and why a cap on its strongest bond matters.
* **Section 3.1** explains the Jordan–Wigner transformation, ordered wedge products and addition of distinct one-particle energies. These tools describe the free mirror and later help bound an interacting chain.

## Translate the exchange strength

Kay's $`N`$ counts every site in the path. Here $`N`$ counts sites on **one side**. Use $`2r`$ sites for the active mirror, with $`r\le N`$. The rest can be disconnected. Kay's bond label becomes $`j=1,\ldots,2r-1`$, and his fields $`B_j`$ vanish in this construction.

The operator $`(X_jX_{j+1}+Y_jY_{j+1})/2`$ swaps a particle with a vacancy with unit matrix element. The coefficient $`J_j`$ in the review therefore measures the hopping itself. In Eq. (6) it is $`\sqrt{j(2r-j)}/2`$, largest at $`j=r`$ with value $`r/2`$. Multiplying by $`2J/r`$ gives the physical couplings

```math
J_j^{\mathrm{phys}}=J\frac{\sqrt{j(2r-j)}}{r}.
```

Kay's spin generator $`J_x`$ is denoted by $`S_x`$ in the mirror proof. The scaled Hamiltonian is $`2S_x/r`$ in [dimensionless time](../science/model.md) $`t=JT`$. A rotation through $`\pi`$ takes $`t=\pi r/2`$. A rotation through $`\pi/2`$ takes $`t=\pi r/4`$.

## Follow two particles

For sites $`1,2`$ occupied initially and $`3,4`$ occupied finally, let $`U`$ denote the one-particle propagator. The wedge in Section 3.1 gives the amplitude

```math
U_{31}U_{42}-U_{32}U_{41}.
```

The relative sign matters before taking the squared modulus. In the four-site mirror, the [full-transfer probability](../science/mirror.md) is $`\sin^8(t/2)`$. At $`t=\pi/2`$ it equals $`1/16`$. Reflection symmetry of the balanced distribution gives the same probability to $`1100`$, the only failure when the target is one particle. The probability of moving at least one is therefore $`15/16`$. The [configuration law](../science/lower.md) extends this distinction to many occupied sites.

## Two roles for the free chain

**A physical protocol.** Choose $`r=q`$ to move the requested number with certainty. To study a rare excess above the sustained rate, choose $`r=\lfloor4t/\pi\rfloor`$ when there is enough room. Stop at the balanced rotation. A determinant gives a distribution over occupied sets, and a [rounded density](../science/lower.md) selects one set with enough particles on the right.

**A comparison for other protocols.** The allowed controls include interactions and dependence on the whole configuration. Their propagators need not have the determinant form. Instead, [weight each configuration](../science/tilt.md) according to its particle positions and bound the growth of its weighted norm. The resulting comparison matrix has precisely the ordered hopping structure of Section 3.1. Distinct modes can contribute to its largest eigenvalue only once each. A [time-dependent weight](../science/upper.md) sharpens this estimate close to the limiting current.

The [two theorems](../science/model.md) compare the protocol and the bound at the same measured count. The [milestones](MILESTONES.md) trace how their probability estimates meet.
