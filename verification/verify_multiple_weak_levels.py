"""Check the several-weak-level Schur crossover by independent word calculations."""

from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import exp, factorial, isclose, prod
import json


def rank_event(word: tuple[int, ...], rank: int) -> bool:
    """Compute the RSK row count by inserting each letter into its current row."""
    rows: list[list[int]] = []
    for letter in word:
        for row in rows:
            position = bisect_right(row, letter)
            if position == len(row):
                row.append(letter)
                break
            row[position], letter = letter, row[position]
        else:
            rows.append([letter])
    return len(rows) == rank


def exact_word_probability(width: int, spectrum: tuple[Fraction, ...]) -> tuple[Fraction, Fraction]:
    """Enumerate all words and differentiate their probabilities, including at zero."""
    rank = len(spectrum)
    probability = derivative = Fraction(0)
    for word in product(range(rank), repeat=width):
        if not rank_event(word, rank):
            continue
        weights = tuple(spectrum[letter] for letter in word)
        probability += prod(weights)
        for position, letter in enumerate(word):
            if letter == rank - 1:
                derivative += prod(weights[:position] + weights[position + 1:])
            elif letter == 0:
                derivative -= prod(weights[:position] + weights[position + 1:])
    return probability, derivative


def full_row_probability(width, spectrum, derivative):
    """Return the full-row probability and slope using greedy subsequence states."""
    rank = len(spectrum)
    zero = type(spectrum[0])(0)
    mass = [zero] * (rank + 1)
    slope = [zero] * (rank + 1)
    mass[0] = zero + 1
    for _ in range(width):
        next_mass = [zero] * (rank + 1)
        next_slope = [zero] * (rank + 1)
        next_mass[rank] = mass[rank]
        next_slope[rank] = slope[rank]
        for stage, (weight, change) in enumerate(zip(reversed(spectrum), reversed(derivative))):
            next_mass[stage] += mass[stage] * (1 - weight)
            next_mass[stage + 1] += mass[stage] * weight
            next_slope[stage] += slope[stage] * (1 - weight) - mass[stage] * change
            next_slope[stage + 1] += slope[stage] * weight + mass[stage] * change
        mass, slope = next_mass, next_slope
    return mass[rank], slope[rank]


def rare_derivative(rank: int) -> tuple[int, ...]:
    return (-1,) + (0,) * (rank - 2) + (1,)


def fisher_fraction(width: int, backgrounds: tuple[float, ...], rare: float) -> float:
    spectrum = (1 - sum(backgrounds) - rare, *backgrounds, rare)
    probability, slope = full_row_probability(width, spectrum, rare_derivative(len(spectrum)))
    quantum_information = 1 / rare + 1 / spectrum[0]
    return slope ** 2 / (width * quantum_information * probability * (1 - probability))


def exact_word_cases() -> int:
    backgrounds_by_rank = {
        3: (Fraction(1, 7),),
        4: (Fraction(1, 8), Fraction(1, 9)),
        5: (Fraction(1, 9), Fraction(1, 9), Fraction(1, 11)),
    }
    checks = 0
    for rank, backgrounds in backgrounds_by_rank.items():
        for rare in (Fraction(0), Fraction(1, 150)):
            spectrum = (1 - sum(backgrounds) - rare, *backgrounds, rare)
            for width in range(rank - 1, rank + 3):
                expected = exact_word_probability(width, spectrum)
                observed = full_row_probability(width, spectrum, rare_derivative(rank))
                assert observed == expected, (rank, width, rare, observed, expected)
                checks += 1
    return checks


def integrated_erlang(rate: float, order: int) -> float:
    """Integrate the Erlang CDF on [0, 1] by expanding its survival polynomial."""
    terms = [rate ** exponent / factorial(exponent) for exponent in range(order)]
    integrated_survival = (order - exp(-rate) * sum(sum(terms[:exponent + 1])
                                                       for exponent in range(order))) / rate
    return 1 - integrated_survival


def poisson_insertion(rates: tuple[float, ...]) -> float:
    """Compute the upper-bound expression by summing over the Poisson weak count."""
    total = sum(rates)
    background = tuple(rate / total for rate in rates)
    spectrum = (*background, 0.0)
    derivative = (*(-weight for weight in background), 1)
    weight = exp(-total)
    expectation = 0.0
    for count in range(160):
        _, coefficient = full_row_probability(count, spectrum, derivative)
        expectation += weight * coefficient
        weight *= total / (count + 1)
    return expectation / total


def crossover_cases() -> list[dict]:
    cases = []
    for rates in ((0.25, 0.25), (1.0, 1.0), (2.0, 2.0), (5.0, 5.0), (1.4, 3.8), (2.0, 2.0, 2.0)):
        if rates[0] == rates[-1]:
            target = integrated_erlang(rates[0], len(rates))
        else:
            first, second = rates
            target = 1 - (
                second * (1 - exp(-first)) / first - first * (1 - exp(-second)) / second
            ) / (second - first)
        averaged = poisson_insertion(rates)
        assert isclose(averaged, target, abs_tol=2e-13, rel_tol=0), (rates, averaged, target)
        width = 50000
        finite = fisher_fraction(width, tuple(rate / width for rate in rates), 1 / width**2)
        assert isclose(finite, target, abs_tol=4e-5, rel_tol=0), (rates, finite, target)
        cases.append({"rates": rates, "copies": width, "full_row_fraction": finite,
                      "poisson_fraction": averaged, "limiting_fraction": target})
    return cases


def check_endpoints() -> dict:
    width = 50000
    rare = 1 / width**3
    single_rate = integrated_erlang(1.0, 1)
    fast_background = 0.1
    hybrid = fisher_fraction(width, (fast_background, 1 / width), rare)
    small = fisher_fraction(width, (fast_background, 1 / width**2), rare)
    large = fisher_fraction(width, (0.1, 0.05), rare)
    assert isclose(hybrid, single_rate, abs_tol=3e-4, rel_tol=0), (hybrid, single_rate)
    assert small < 2e-5, small
    assert 1 - 1e-3 < large <= 1 + 1e-8, large
    return {"one_fast_rate": hybrid, "one_finite_rate_limit": single_rate,
            "one_zero_rate": small, "all_fast_rates": large}


def main() -> None:
    print(json.dumps({
        "status": "pass",
        "exact_word_cases": exact_word_cases(),
        "crossover_examples": crossover_cases(),
        "endpoint_examples": check_endpoints(),
    }, indent=2))


if __name__ == "__main__":
    main()
