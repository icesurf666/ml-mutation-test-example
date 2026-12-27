"""A small, self-contained version of the repair disagreement metric."""

from collections.abc import Sequence


def disagreement_pp(
    truth: Sequence[int],
    original: Sequence[int],
    damaged: Sequence[int],
    repair_a: Sequence[int],
    repair_b: Sequence[int],
) -> float:
    """Percentage of lost examples recovered by exactly one repair."""
    if len({len(truth), len(original), len(damaged), len(repair_a), len(repair_b)}) != 1:
        raise ValueError("All prediction arrays must have the same length")

    lost = [original[i] == truth[i] and damaged[i] != truth[i] for i in range(len(truth))]
    lost_count = sum(lost)
    if lost_count == 0:
        raise ValueError("The damaged model must lose at least one original answer")

    recovered_a = [lost[i] and repair_a[i] == truth[i] for i in range(len(truth))]
    recovered_b = [lost[i] and repair_b[i] == truth[i] for i in range(len(truth))]
    minima = (
        sum(recovered_a),
        sum(recovered_b),
        sum(a and b for a, b in zip(recovered_a, recovered_b)),
    )
    return 100 * (minima[0] + minima[1] - 2 * minima[2]) / lost_count
