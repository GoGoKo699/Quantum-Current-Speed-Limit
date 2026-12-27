"""Finite checks for hard-core transport. Run with Python 3, NumPy and SciPy."""

from itertools import combinations
from math import cos, log, pi, sin, sqrt, tanh

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import eigvalsh, expm


def configurations(n):
    """List occupation vectors and all rightward hops in the n-particle sector."""
    states = list(combinations(range(2 * n), n))
    index = {s: i for i, s in enumerate(states)}
    occ = np.zeros((len(states), 2 * n))
    edges = []
    for i, s in enumerate(states):
        occ[i, list(s)] = 1
        for k, site in enumerate(s):
            if site + 1 < 2 * n and site + 1 not in s:
                dest = s[:k] + (site + 1,) + s[k + 1:]
                edges.append((i, index[dest], site + 1))
    return occ, edges


def mirror(n, occ, edges):
    """Exponentiate the exchange Hamiltonian directly in the occupation basis."""
    H = np.zeros((len(occ), len(occ)))
    for a, b, j in edges:
        H[a, b] = H[b, a] = sqrt(j * (2 * n - j)) / n

    # First and last configurations are the two opposite domain walls.
    for angle in (pi / 6, pi / 4, pi / 2):
        prob = abs(expm(-1j * n * angle * H)[:, 0]) ** 2
        assert_allclose(prob[-1], sin(angle) ** (2 * n * n), rtol=1e-8, atol=0)
        if angle == pi / 4:
            balanced = prob

    # Compare every mass with the inverse product of occupied-hole distances.
    distance = np.abs(np.subtract.outer(np.arange(2 * n), np.arange(2 * n)))
    weights = np.array([1 / np.prod(distance[np.ix_(s == 1, s == 0)], dtype=float)
                        for s in occ])
    error = np.max(abs(balanced - weights / weights.sum()))
    assert_allclose(balanced, weights / weights.sum(), atol=1e-12, rtol=0)
    even = np.all(occ[:, ::2] == 1, axis=1)
    assert_allclose(balanced[even], [2.0 ** (-n)], atol=1e-12, rtol=0)
    print(f"n={n}  balanced error {error:.2e}")


def pressure(n, occ, edges, rng):
    """Compare instantaneous norm growth with the top n one-body eigenvalues."""
    field = rng.uniform(-0.5, 0.5, 2 * n)
    velocity = rng.normal(0, 0.3, 2 * n)
    hops = np.sinh(abs(np.diff(field)))
    K = np.diag(velocity) + np.diag(hops, 1) + np.diag(hops, -1)
    cap = eigvalsh(K)[-n:].sum()
    F = (occ @ field).repeat(2)
    dF = (occ @ velocity).repeat(2)

    def random_block():
        return rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))

    for aligned in (False, True):
        H = np.zeros((len(F), len(F)), dtype=complex)
        for k in range(0, len(F), 2):
            H[k:k + 2, k:k + 2] = random_block()
        for a, b, j in edges:
            if aligned:
                block = 1j * np.sign(field[j] - field[j - 1]) * np.eye(2)
            else:
                raw = random_block()
                block = raw / np.linalg.norm(raw, 2)
            H[2*b:2*b + 2, 2*a:2*a + 2] = block
        H = H + H.conj().T
        A = np.diag(dF) - 1j * H * np.exp(np.subtract.outer(F, F))
        rate = eigvalsh((A + A.conj().T) / 2)[-1]
        if aligned:
            assert_allclose(rate, cap, atol=1e-11, rtol=0)
        elif rate > cap + 1e-11:
            raise AssertionError("Random ancilla blocks exceeded the spectral bound")
        else:
            random_rate = rate
    print(f"n={n}  random growth {random_rate:.8f}  aligned {rate:.8f}  cap {cap:.8f}")


def constants():
    # Positive spectrum of each uniform segment in the static estimate.
    for m in (1, 3, 5, 9, 31):
        A = np.diag(np.ones(m), 1)
        total = np.maximum(eigvalsh(A + A.T), 0).sum()
        assert_allclose(total, 1 / sin(pi / (2 * (m + 2))) - 1, atol=1e-12, rtol=0)

    # y = sin(theta) resolves the square-root edge of the semicircle.
    def moment(k, p):
        return quad(lambda x: sin(x)**k * (2 * cos(x) / pi)**p * cos(x),
                    -pi / 2, pi / 2)[0]

    cubic, variance = moment(0, 3), moment(2, 1)
    c = 8 / pi
    one_end = cubic / (3 * pi * c) + c * variance / (16 * pi)
    upper_cost = 1 / (4 * one_end)  # Two time boundaries and squared amplitude.
    lower_cost = -4 * quad(lambda r: log(tanh(r / 2)), 0, np.inf, epsrel=1e-11)[0]
    assert_allclose([upper_cost, lower_cost], pi**2, atol=1e-9, rtol=0)
    print(f"upper cost {upper_cost:.10f}  lower cost {lower_cost:.10f}")


if __name__ == "__main__":
    rng = np.random.default_rng(68)
    for n in (2, 3, 4):
        occ, edges = configurations(n)
        mirror(n, occ, edges)
        pressure(n, occ, edges, rng)
    constants()
