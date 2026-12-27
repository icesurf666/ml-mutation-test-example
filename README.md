# A five-row mutation test for an ML metric

This is a dependency-free teaching example for [I Injected 16 Bugs Into My ML Experiment. The Tests Caught Only 5.](https://www.pkazantsev.com/writing/nerv-mutation-testing/). It uses invented predictions and a small reimplementation of the metric described in the article. It needs no files or data from the research project.

The original model answers all five rows correctly. Damage makes it lose two answers. Repair A recovers one; repair B recovers the other. The repairs disagree on both lost rows, so the metric is `2 / 2 × 100 = 100` percentage points.

Run the test with Python 3.10 or later:

```bash
python3 test_metric.py
```

To reproduce the escaped mutation, change the final denominator in `metric.py` from `lost_count` to `len(truth)` and rerun the test. The result becomes `2 / 5 × 100 = 40`, and the assertion fails. Restore `lost_count` to make it pass again.
