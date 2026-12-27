# Quantum Current Speed Limit

**How quickly can a chain move a crowd of particles through one bond?**

Start with the left half of an open chain full and the right half empty.
Each site holds at most one particle. Every move exchanges a particle
and a neighboring vacancy with hopping amplitude at most $`J`$.
Measure the number on the right at an appointed time.

The sharp sustained current is **$`2J/\pi`$**. A fixed chain reaches
it. Even if a controller can change every hop in response to the whole
occupation pattern, saving a fixed fraction of the transfer time makes
success exponentially unlikely in the **square** of the requested count.

## Two ways to run the chain

| Goal | Protocol and guarantee |
| --- | --- |
| Move $`q`$ particles with certainty | Activate the central $`2q`$ sites with [mirror couplings](science/mirror.md). Run for $`\pi q/(2J)`$. |
| Finish a fixed fraction earlier | At that shorter time the mirror and a [bound on every controller](science/tilt.md) give the same order of log probability, $`-\Theta(q^2)`$. |
| Exceed the limiting rate slightly | Run a [larger mirror halfway](science/lower.md). It attains the optimal leading probability cost, even compared with interacting chains. |

For the last row write $`t=JT`$, where $`T`$ is physical time.
Ask for at least $`\lceil(2/\pi+\rho)t\rceil`$ particles. With enough
sites, the best success probability has leading cost

```math
-\log P_* \sim \frac{\pi^2\rho^2 t^2}{\log(1/\rho)} .
```

Take large time first, then small positive excess $`\rho`$. The
[precise theorem](science/model.md) states this using lower and upper
limits. The rate concerns sustained transport. A single bond can carry
a larger instantaneous current.

## Why exclusion matters

A particle crossing the middle needs a vacant site on the right. The
next particle needs another vacancy. Counting across a band of nearby
bonds makes this constraint quantitative. Each mode of the resulting
comparison problem can contribute only once. Summing the positive
modes gives the limiting current.

1. Read the [model and theorems](science/model.md).
2. Compare the [spectral bound](science/tilt.md) with the [mirror and its limits](science/mirror.md).
3. For the sharp coefficient, pair the [moving counting potential](science/upper.md) with the [probability of one final configuration](science/lower.md).
4. See [related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib).

## Learn and reproduce

The [guide to Kay's review](learning/KAY_BRIDGE.md) works through the
four-site example. The [30 milestones](learning/MILESTONES.md) connect
that example to the two proofs. The [reading guide](llms.txt) maps
questions to their sources.

With NumPy and SciPy installed, run

```bash
python3 verification/check_transport.py
```

The [verification notes](verification/README.md) explain the finite
tests, tolerances and analytical limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
