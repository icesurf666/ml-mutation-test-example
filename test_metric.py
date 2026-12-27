"""Run with: python3 test_metric.py"""

from metric import disagreement_pp

truth = (0, 0, 0, 0, 0)
original = (0, 0, 0, 0, 0)
damaged = (1, 1, 0, 0, 0)  # Two answers lost.
repair_a = (0, 1, 0, 0, 0)  # Recovers the first.
repair_b = (1, 0, 0, 0, 0)  # Recovers the second.

actual = disagreement_pp(
    truth, original, damaged,
    repair_a, repair_b,
)
assert actual == 100.0, (
    f"{actual} != 100.0"
)
print("Denominator test passed: 100.0 percentage points")
