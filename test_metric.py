import unittest

from metric import disagreement_pp


class DisagreementTests(unittest.TestCase):
    def test_denominator_is_lost_cohort_not_all_rows(self):
        truth = (0, 0, 0, 0, 0)
        original = (0, 0, 0, 0, 0)
        damaged = (1, 1, 0, 0, 0)  # Only the first two answers were lost.
        repair_a = (0, 1, 0, 0, 0)  # Recovers the first lost answer.
        repair_b = (1, 0, 0, 0, 0)  # Recovers the second lost answer.

        self.assertEqual(
            disagreement_pp(truth, original, damaged, repair_a, repair_b),
            100.0,
        )


if __name__ == "__main__":
    unittest.main()
