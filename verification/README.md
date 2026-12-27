# Finite checks

From the repository root with Python 3, NumPy and SciPy, run

```bash
python3 verification/check_transport.py
```

Tested with NumPy 2.3.5 and SciPy 1.17.0. No data files or network
access are needed. A successful run exits with status zero. The last
line should read

```text
upper cost 9.8696044011  lower cost 9.8696044011
```

The preceding rows report the half-length, largest absolute probability
error and two norm-growth rates. Rounding near machine precision can
vary across numerical libraries.

* **Exact evolution on 4, 6 and 8 sites.** Build the Hamiltonian from
  binary occupations and exponentiate it. Compare the fully reversed
  probability at three times with the [spin formula](../science/mirror.md)
  to relative tolerance $`10^{-8}`$. At the balanced time compare every
  [configuration probability](../science/lower.md) with the inverse
  occupied–vacant distance product after normalization, and check the
  alternating set separately, to absolute tolerance $`10^{-12}`$.
* **Controller blocks.** Use seed 68 and a two-dimensional ancilla.
  Compute the largest eigenvalue of the Hermitian part of the transformed
  many-body generator. Random complex blocks must obey the [spectral
  bound](../science/tilt.md), and aligned phases must attain the
  fixed-number bound within $`10^{-11}`$. Saturation here refers to
  instantaneous norm growth.
* **Constants.** Check the static path sum through 31 bonds on selected
  odd sizes. Integrate the semicircle moments in the [moving potential](../science/upper.md)
  and the logarithmic kernel in the [construction](../science/lower.md)
  separately. The latter uses the substitution $`u=e^{-r}`$ in the
  odd-power integral. Both costs must agree with $`\pi^2`$ within
  $`10^{-9}`$.

The checks can detect normalization, sign and counting mistakes. The
uniformity in the controls and the order of limits are proved in the
[scientific account](../science/model.md).
