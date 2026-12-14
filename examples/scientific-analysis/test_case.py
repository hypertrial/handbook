import json
from pathlib import Path
import unittest

from case import assess, estimate


FIXTURE = json.loads(Path(__file__).with_name("fixtures.json").read_text())


def run(observations):
    return estimate(
        observations, FIXTURE["sample_size"], FIXTURE["repetitions"], FIXTURE["seed"]
    )


class ScientificAnalysisTests(unittest.TestCase):
    def test_seed_reproducibility_and_analytic_mean(self):
        observed = run(FIXTURE["observations"])
        self.assertEqual(observed, run(FIXTURE["observations"]))
        self.assertTrue(
            assess(observed, FIXTURE["population_reference_mean"], FIXTURE["tolerance"])
        )

    def test_biased_sampling_control(self):
        observed = run([2.0, 4.0])
        self.assertFalse(
            assess(observed, FIXTURE["population_reference_mean"], FIXTURE["tolerance"])
        )

    def test_empty_and_nonfinite_inputs_rejected(self):
        with self.assertRaises(ValueError):
            run([])
        with self.assertRaises(ValueError):
            run([float("nan")])
        self.assertFalse(assess(float("nan"), 5.0, 0.15))


if __name__ == "__main__":
    unittest.main()
