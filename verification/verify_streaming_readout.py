"""Check the finite SWAP transcripts and the full qutrit Fisher matrix."""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
import json
from math import ceil, expm1, log1p, sqrt

import numpy as np

QUTRIT = np.eye(3, dtype=complex)
BASIS_PAIRS = tuple(combinations(range(3), 2))
CERTIFIED_FRACTION = (7 / 8) ** 2 / (6 * 168**2)
SEED = 20261130


def spectral_probabilities(eta, p):
    """Return both parity probabilities and their two population gradients."""
    a = 1 - eta - p
    tau = a * eta + a * p + eta * p
    determinant = a * eta * p
    omega = determinant / tau**2
    tau_gradient = (a - eta, a - p)
    determinant_gradient = (p * (a - eta), eta * (a - p))
    omega_gradient = tuple(
        ds / tau**2 - 2 * determinant * dt / tau**3
        for dt, ds in zip(tau_gradient, determinant_gradient, strict=True)
    )
    return tau, omega, tau_gradient, omega_gradient


def exact_transcripts():
    """Enumerate the entire flag record and compare its score covariance."""
    checks = 0
    for eta, p in ((Fraction(7, 40), Fraction(1, 30)), (Fraction(1, 16), Fraction(1, 16))):
        tau, omega, grad_tau, grad_omega = spectral_probabilities(eta, p)
        a = 1 - eta - p
        jacobian = grad_tau[0] * grad_omega[1] - grad_tau[1] * grad_omega[0]
        assert jacobian == (eta - p) * (a - eta) * (a - p) / tau**2
        for pairs in range(2, 8):
            mean_comparisons = pairs * tau / 2 - (1 - (1 - 2 * tau) ** pairs) / 4
            probability_sum = Fraction(0)
            score_covariance = [[Fraction(0) for _ in range(2)] for _ in range(2)]
            for signs in product((0, 1), repeat=pairs):
                negatives = sum(signs)
                comparisons = negatives // 2
                flag_weight = tau**negatives * (1 - tau) ** (pairs - negatives)
                flag_score = negatives / tau - (pairs - negatives) / (1 - tau)
                for outcomes in product((0, 1), repeat=comparisons):
                    detections = sum(outcomes)
                    compared = omega**detections * (1 - omega) ** (comparisons - detections)
                    outcome_score = detections / omega - (comparisons - detections) / (1 - omega)
                    weight = flag_weight * compared
                    probability_sum += weight
                    score = tuple(
                        flag_score * first + outcome_score * second
                        for first, second in zip(grad_tau, grad_omega, strict=True)
                    )
                    for row, column in product(range(2), repeat=2):
                        score_covariance[row][column] += weight * score[row] * score[column]
            assert probability_sum == 1
            for row, column in product(range(2), repeat=2):
                expected = (
                    pairs * grad_tau[row] * grad_tau[column] / (tau * (1 - tau))
                    + mean_comparisons * grad_omega[row] * grad_omega[column] / (omega * (1 - omega))
                )
                assert score_covariance[row][column] == expected
            checks += 1
    return checks


def fixed_measurements():
    """Construct the laboratory antisymmetric encoding and four qutrit bases."""
    wedge_columns = []
    for i, j in BASIS_PAIRS:
        wedge_columns.append(
            (np.kron(QUTRIT[:, i], QUTRIT[:, j]) - np.kron(QUTRIT[:, j], QUTRIT[:, i])) / sqrt(2)
        )
    wedge = np.column_stack(wedge_columns)

    labels = np.arange(3)
    design_vectors = list(QUTRIT.T)
    for quadratic, linear in product(range(3), repeat=2):
        phase = 2j * np.pi * (quadratic * labels**2 + linear * labels) / 3
        design_vectors.append(np.exp(phase) / sqrt(3))
    projectors = [np.outer(vector, vector.conj()) for vector in design_vectors]
    effects = np.array(projectors) / 4
    swap = np.eye(9).reshape(3, 3, 3, 3).transpose(1, 0, 2, 3).reshape(9, 9)
    np.testing.assert_allclose(wedge @ wedge.conj().T, (np.eye(9) - swap) / 2, atol=1e-14)
    np.testing.assert_allclose(effects.sum(axis=0), QUTRIT, atol=1e-14)
    np.testing.assert_allclose(
        sum(np.kron(projector, projector) for projector in projectors),
        np.eye(9) + swap,
        atol=1e-14,
    )
    return wedge, effects


def design_fisher(state, tangents, effects):
    probabilities = np.einsum("aij,ji->a", effects, state).real
    gradients = np.einsum("aij,bji->ab", effects, tangents).real
    assert np.all(probabilities > 0)
    return (gradients.T / probabilities) @ gradients


def comparison_fisher(eta, p, copies):
    tau, omega, first_gradient, second_gradient = spectral_probabilities(eta, p)
    pairs = copies // 2
    mean_comparisons = pairs * tau / 2 + expm1(pairs * log1p(-2 * tau)) / 4
    return (
        pairs * np.outer(first_gradient, first_gradient) / (tau * (1 - tau))
        + mean_comparisons * np.outer(second_gradient, second_gradient) / (omega * (1 - omega))
    )


def check_full_fisher(wedge, effects):
    """Compare the finite POVM with the full SLD matrix in rotated bases."""
    rng = np.random.default_rng(SEED)
    basis = [np.diag([-1, 1, 0]), np.diag([-1, 0, 1])]
    for i, j in BASIS_PAIRS:
        operator = np.outer(QUTRIT[:, i], QUTRIT[:, j])
        basis.extend([operator + operator.conj().T, 1j * (operator - operator.conj().T)])
    basis = np.array(basis)
    count = 0
    minimum = 1.0
    maximum = 0.0
    for eta, ratio in product((1e-7, 1e-4, 0.05, 1 / 16), (1e-5, 0.4999, 0.5, 0.75, 1)):
        p = eta * ratio
        copies = ceil(8 / eta)
        eigenvalues = np.array([1 - eta - p, eta, p])
        sld_weights = 2 / (eigenvalues[:, None] + eigenvalues[None, :])
        sld = np.einsum("aij,bij,ij->ab", basis.conj(), basis, sld_weights).real
        whiten = np.linalg.inv(np.linalg.cholesky(sld))
        comparison = np.zeros((8, 8))
        comparison[:2, :2] = comparison_fisher(eta, p, copies)
        tau, omega, _, _ = spectral_probabilities(eta, p)
        for _ in range(12):
            normal = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            unitary, _ = np.linalg.qr(normal)
            rho = (unitary * eigenvalues) @ unitary.conj().T
            tangents = unitary @ basis @ unitary.conj().T
            encoded = wedge.conj().T @ np.kron(rho, rho) @ wedge
            encoded_tangents = np.array([
                wedge.conj().T @ (np.kron(delta, rho) + np.kron(rho, delta)) @ wedge
                for delta in tangents
            ])
            normalized_wedge = encoded / tau
            comparison_probability = (1 - np.trace(normalized_wedge @ normalized_wedge).real) / 2
            # The projected pair is computed by subtracting lab-basis amplitudes
            # of order one, then dividing by the small wedge trace.
            projection_tolerance = 16 * np.finfo(float).eps / tau
            np.testing.assert_allclose(
                comparison_probability, omega, rtol=0, atol=projection_tolerance,
            )
            tau_gradient = np.trace(encoded_tangents, axis1=1, axis2=2).real
            raw_fisher = copies * design_fisher(rho, tangents, effects)
            pair_fisher = (copies // 2) * (
                design_fisher(encoded, encoded_tangents, effects)
                + np.outer(tau_gradient, tau_gradient) / (1 - tau)
            )
            total = (raw_fisher + pair_fisher + comparison) / (3 * copies)
            relative = np.linalg.eigvalsh(whiten @ total @ whiten.T)
            assert relative[0] >= CERTIFIED_FRACTION
            assert relative[-1] <= 1 + 1e-12
            minimum = min(minimum, float(relative[0]))
            maximum = max(maximum, float(relative[-1]))
            count += 1
    return count, minimum, maximum


def check_crossover():
    diagnostics = []
    eta = 1e-7
    p = eta * 1e-7
    a = 1 - eta - p
    for width in (0.05, 0.2, 1.0, 1.5936, 3.0, 10.0, 30.0):
        copies = ceil(width / eta)
        observed = comparison_fisher(eta, p, copies)[1, 1] / (copies * (1 / p + 1 / a))
        limit = (1 + expm1(-width) / width) / 4
        assert abs(observed - limit) < 2e-6
        diagnostics.append({"k_eta": width, "finite_fraction": observed, "limit": limit})
    return diagnostics


def main():
    wedge, effects = fixed_measurements()
    case_count, minimum, maximum = check_full_fisher(wedge, effects)
    print(json.dumps({
        "status": "PASS",
        "qutrit_design_moments": "PASS",
        "exact_transcript_cases": exact_transcripts(),
        "full_fisher_cases": case_count,
        "minimum_sampled_fraction": minimum,
        "maximum_sampled_fraction": maximum,
        "proved_fraction": CERTIFIED_FRACTION,
        "crossover_examples": check_crossover(),
    }, indent=2))


if __name__ == "__main__":
    main()
