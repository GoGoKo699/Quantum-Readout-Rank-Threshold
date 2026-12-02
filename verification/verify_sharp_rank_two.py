"""Reproduce the branch identities of the sharp rank-two pair readout."""
from __future__ import annotations

from itertools import combinations
import json

import numpy as np


def haar_basis(dimension: int, rng: np.random.Generator) -> np.ndarray:
    sample = rng.normal(size=(dimension, dimension))
    sample = sample + 1j * rng.normal(size=sample.shape)
    basis, triangular = np.linalg.qr(sample)
    diagonal = np.diag(triangular)
    return basis * (diagonal / np.abs(diagonal))


def wedge_basis(basis: np.ndarray) -> np.ndarray:
    columns = [
        (np.kron(basis[:, i], basis[:, j]) - np.kron(basis[:, j], basis[:, i])) / np.sqrt(2)
        for i, j in combinations(range(len(basis)), 2)
    ]
    return np.column_stack(columns)


def qutrit_mub_rays() -> np.ndarray:
    j = np.arange(3)
    rays = list(np.eye(3, dtype=complex))
    rays.extend(
        np.exp(2j * np.pi * (s * j * j + l * j) / 3) / np.sqrt(3)
        for s in range(3) for l in range(3)
    )
    return np.asarray(rays)


def tangent_frame(basis: np.ndarray) -> list[np.ndarray]:
    r = [np.outer(column, column.conj()) for column in basis.T]
    frame = [r[1] - r[0]]
    for i, j in [(0, 1), *((i, j) for i in range(2) for j in range(2, len(basis)))]:
        entry = np.outer(basis[:, i], basis[:, j].conj())
        frame.extend((entry + entry.conj().T, 1j * (entry - entry.conj().T)))
    return frame


def score_matrix(derivatives: np.ndarray, probabilities: np.ndarray) -> np.ndarray:
    supported = probabilities > 1e-18
    scores = derivatives[:, supported] / np.sqrt(probabilities[supported])
    return scores @ scores.T


def optimal_branch_case(dimension: int, b: float, rng: np.random.Generator) -> float:
    a = 1 - b
    eigenbasis = haar_basis(dimension, rng)
    frame = tangent_frame(eigenbasis)
    rho = (eigenbasis[:, :2] * [a, b]) @ eigenbasis[:, :2].conj().T
    pair_rho = np.kron(rho, rho)
    derivatives = np.array([np.kron(A, rho) + np.kron(rho, A) for A in frame])

    # The qutrit design gives a separately computed finite symmetric-branch record.
    symmetric = 2 * np.real(np.einsum("aij,bji->ab", frame, frame))
    if dimension == 3:
        rays = qutrit_mub_rays()
        twins = np.array([np.kron(ray, ray) for ray in rays])
        p_plus = np.einsum("yi,ij,yj->y", twins.conj(), pair_rho, twins).real / 2
        dp_plus = np.einsum("yi,aij,yj->ay", twins.conj(), derivatives, twins).real / 2
        np.testing.assert_allclose(score_matrix(dp_plus, p_plus), symmetric, atol=5e-10)
        np.testing.assert_allclose(sum(p_plus), 1 - a * b, atol=2e-15)

    # Match tensor-based raw branch scores with the exact isotropic wedge formula.
    # The second setting rotates every tangent by a common quarter phase. This
    # verifies the covariance argument at the sampled state using only two settings.
    first = haar_basis(dimension, rng)
    dark = eigenbasis[:, 2:]
    second = (np.eye(dimension) + (1j - 1) * dark @ dark.conj().T) @ first
    branch = np.zeros_like(symmetric)
    for setting in (first, second):
        wedge = wedge_basis(setting)
        np.testing.assert_allclose(wedge.conj().T @ wedge, np.eye(wedge.shape[1]), atol=2e-15)
        p_minus = np.einsum("iy,ij,jy->y", wedge.conj(), pair_rho, wedge).real
        dp_minus = np.einsum("iy,aij,jy->ay", wedge.conj(), derivatives, wedge).real
        np.testing.assert_allclose(sum(p_minus), a * b, atol=2e-15)
        np.testing.assert_allclose(np.sum(dp_minus, axis=1), [a - b] + [0] * (len(frame) - 1), atol=3e-15)
        branch += score_matrix(dp_minus, p_minus) / 2

    copies = 2 * (dimension - 2)
    qfi = np.array([2 / (a * b), 8, 8] + [8 / a] * copies + [8 / b] * copies)
    scale = 1 / np.sqrt(qfi)
    normalized = (symmetric + branch) * np.outer(scale, scale)
    fractions = [.5] * 3 + [(1 + a) / 4] * copies + [(1 + b) / 4] * copies
    error = np.max(np.abs(normalized - np.diag(fractions)))
    np.testing.assert_allclose(normalized, np.diag(fractions), atol=1e-8, rtol=0)
    return float(error)


def main() -> None:
    rng = np.random.default_rng(6353)
    errors = [
        optimal_branch_case(d, b, rng)
        for d in (3, 4, 5)
        for b in (.5, .4, .25, .01, .0001)
        for _ in range(4)
    ]
    print(json.dumps({
        "status": "pass",
        "full_fisher_matrix_cases": len(errors),
        "maximum_fraction_matrix_error": max(errors),
    }, indent=2))


if __name__ == "__main__":
    main()
