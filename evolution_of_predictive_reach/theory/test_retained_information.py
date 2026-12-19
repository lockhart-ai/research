"""Analytic checks for retained-information.md, with no population runs.

The thermal example uses a signal and two readings. The fuel example
uses successive forms and their encodings as internal states.
All entropies are in bits. Each calculation uses the finite joint law,
independently of the planned estimator and the design scripts.
"""

from collections import Counter
from itertools import product
from math import expm1, fsum, log, log2
from unittest import TestCase, main


BIT_TRIPLES = tuple(product((0, 1), repeat=3))
FAIR_PROBABILITY = 0.5
REGIME_SWITCH_PROBABILITY = 0.02
EMISSION_ERROR_PROBABILITY = 0.25
CALIBRATION_TOTAL = 10_000
RATE_TIMES_DURATION = (-log(0.8) / 2, -log(0.2) / 2)


def entropy(probabilities, *coordinates):
    """Marginal entropy of the selected coordinates of a discrete distribution."""
    masses = {}
    for triple, probability in probabilities.items():
        outcome = tuple(triple[index] for index in coordinates)
        masses[outcome] = masses.get(outcome, 0.0) + probability
    return -fsum(mass * log2(mass) for mass in masses.values() if mass)


def probability_of_triple(forms):
    """Sum out the three hidden regimes, starting at stationarity."""
    def likelihood(regimes):
        weight = FAIR_PROBABILITY
        for previous, current in zip(regimes, regimes[1:]):
            weight *= (REGIME_SWITCH_PROBABILITY if previous != current
                       else 1 - REGIME_SWITCH_PROBABILITY)
        for regime, form in zip(regimes, forms):
            weight *= (EMISSION_ERROR_PROBABILITY if regime != form
                       else 1 - EMISSION_ERROR_PROBABILITY)
        return weight

    return fsum(likelihood(regimes) for regimes in BIT_TRIPLES)


class RetainedInformationTests(TestCase):
    def test_two_readings_can_inform_when_neither_endpoint_does(self):
        readings = {}
        for signal, before, after in BIT_TRIPLES:
            flip = -expm1(-2 * RATE_TIMES_DURATION[signal]) / 2
            transition = flip if before != after else 1 - flip
            readings[signal, before, after] = FAIR_PROBABILITY**2 * transition

        self.assertAlmostEqual(fsum(readings.values()), 1)
        signal_entropy = entropy(readings, 0)
        for endpoint in (1, 2):
            self.assertAlmostEqual(entropy(readings, endpoint), 1)
            held = signal_entropy + entropy(readings, endpoint) - entropy(readings, 0, endpoint)
            self.assertAlmostEqual(held, 0)

        # A saved copy of the first reading changes the physical boundary.
        joint_entropy = entropy(readings, 1, 2)
        self.assertAlmostEqual(joint_entropy - entropy(readings, 1), 0.811278124459, places=10)
        both = signal_entropy + joint_entropy - entropy(readings, 0, 1, 2)
        self.assertAlmostEqual(both, 0.091305030437, places=10)

    def test_identical_preparations_can_hide_a_predictive_record(self):
        fuel = {forms: probability_of_triple(forms) for forms in BIT_TRIPLES}
        self.assertAlmostEqual(fsum(fuel.values()), 1)
        captured = fsum(mass for (_, last, arriving), mass in fuel.items() if last == arriving)
        self.assertAlmostEqual(captured, 0.62)

        # The two readers prepare for the last form. Only one keeps the older one.
        arriving_entropy = entropy(fuel, 2)
        given_last = entropy(fuel, 1, 2) - entropy(fuel, 1)
        given_both = entropy(fuel, 0, 1, 2) - entropy(fuel, 0, 1)
        self.assertAlmostEqual(arriving_entropy - given_last, 0.041957977774, places=10)
        self.assertAlmostEqual(arriving_entropy - given_both, 0.066045545309, places=10)
        self.assertAlmostEqual(given_last - given_both, 0.024087567535, places=10)

    def test_align_state_labels_before_combining_counts(self):
        # Use the integer weights from the two-reader calibration. Reversing
        # labels in just one copy should be detectable before alignment.
        counts = Counter()
        for forms in BIT_TRIPLES:
            older, last, arriving = forms
            state = 2 * older + last
            weight = CALIBRATION_TOTAL * probability_of_triple(forms)
            self.assertAlmostEqual(weight, round(weight))
            counts[state, last, arriving] = round(weight)
        self.assertEqual(sum(counts.values()), CALIBRATION_TOTAL)

        def held_information(rows):
            total_count = sum(rows.values())
            law = {triple: count / total_count for triple, count in rows.items()}
            return entropy(law, 0) + entropy(law, 2) - entropy(law, 0, 2)

        def reverse_labels(rows):
            largest_label = max(state for state, _, _ in rows)
            return Counter({(largest_label - state, last, arriving): count
                            for (state, last, arriving), count in rows.items()})

        backwards = reverse_labels(counts)
        self.assertAlmostEqual(held_information(counts + backwards), 0)
        aligned = counts + reverse_labels(backwards)
        self.assertEqual(aligned, counts + counts)
        self.assertAlmostEqual(held_information(aligned), 0.066045545309, places=10)


if __name__ == "__main__":
    main()
