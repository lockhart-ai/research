"""Analytic checks for retained-information.md, with no population runs.

The record checks score a structure and a trace against the same delivery.
The thermal example uses a signal and two readings. The fuel checks use
successive forms and compare preparations of the same counter.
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


def predictive_scores(law):
    """Predict a target (column 2) from either column alone and from both."""
    target_entropy = entropy(law, 2)

    def information(*columns):
        return entropy(law, *columns) + target_entropy - entropy(law, *columns, 2)

    return information(0), information(1), information(0, 1)


def orientation_law(error_probability):
    """Return probabilities for (orientation, mark, next delivery site)."""
    law = {}
    for orientation, mark, site in BIT_TRIPLES:
        reported_correctly = mark == int(orientation == site)
        likelihood = 1 - error_probability if reported_correctly else error_probability
        if likelihood:
            law[orientation, mark, site] = FAIR_PROBABILITY**2 * likelihood
    return law


# Rows give regime 0 and regime 1 for each pre-arrival counter value.
COUNTER_WEIGHTS = ((1039, 79), (373, 157), (157, 373), (79, 1039))


def counter_step(prepared_forms):
    """Compute the next joint law and the current action and success rates."""
    stationary = {(state, regime): count for state, row in enumerate(COUNTER_WEIGHTS)
                  for regime, count in enumerate(row)}
    normalizer = sum(stationary.values())
    stationary = {pair: count / normalizer for pair, count in stationary.items()}
    ceiling = len(COUNTER_WEIGHTS) - 1
    updated = Counter()
    readings = Counter()
    for (state, regime), mass in stationary.items():
        for arriving in (0, 1):
            emission = (1 - EMISSION_ERROR_PROBABILITY if regime == arriving
                        else EMISSION_ERROR_PROBABILITY)
            next_state = min(state + 1, ceiling) if arriving else max(state - 1, 0)
            readings[state, prepared_forms[state], arriving] += mass * emission
            updated[next_state, regime] += mass * emission * (1 - REGIME_SWITCH_PROBABILITY)
            updated[next_state, 1 - regime] += mass * emission * REGIME_SWITCH_PROBABILITY
    match = fsum(mass for (_, prepared, arriving), mass in readings.items() if arriving == prepared)
    return stationary, updated, predictive_scores(readings), match


class RetainedInformationTests(TestCase):
    def test_copying_or_relocating_a_cue_never_doubles_it(self):
        # One reliable cue predicts the delivery. Zero denotes a constant store.
        for internal, external in ((False, True), (True, True), (True, False)):
            law = {(site if internal else 0, site if external else 0, site): FAIR_PROBABILITY
                   for site in (0, 1)}
            self.assertEqual(predictive_scores(law), (int(internal), int(external), 1))

    def test_joint_prediction_can_change_with_both_individual_scores_fixed(self):
        for error, expected in ((0.5, 0), (0.25, 0.188721875541), (0, 1)):
            law = orientation_law(error)
            self.assertAlmostEqual(fsum(law.values()), 1)
            self.assertAlmostEqual(entropy(law, 0, 1), 2)
            internal, trace, joint = predictive_scores(law)
            self.assertAlmostEqual(internal, 0)
            self.assertAlmostEqual(trace, 0)
            self.assertAlmostEqual(joint, expected, places=10)

    def test_reversing_preparation_preserves_information_and_reverses_capture(self):
        for prepared, expected in (((0, 0, 1, 1), 0.678398058252),
                                   ((1, 1, 0, 0), 0.321601941748)):
            stationary, updated, scores, match = counter_step(prepared)
            self.assertEqual(set(updated), set(stationary))
            for pair, mass in stationary.items():
                self.assertAlmostEqual(updated[pair], mass, places=12)
            held, action, joint = scores
            self.assertAlmostEqual(held, 0.102903608739, places=10)
            self.assertAlmostEqual(action, 0.093884989715, places=10)
            self.assertAlmostEqual(joint, held, places=12)
            self.assertAlmostEqual(match, expected, places=10)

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
