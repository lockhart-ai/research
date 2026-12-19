"""Characterise the candidate fuel sources for iteration I010, before any population is run.

No population, no copying and no selection appear in this file. It answers three
questions about the proposed environments and the proposed kind of structure, exactly
(by Markov-chain algebra, not by sampling):

1. How much is there to know?  For each fuel source, the information that the last
   few fuel forms carry about the next one, as a function of how many are remembered.
2. What can a structure with a given number of internal states hold?  For every
   possible transition table of a structure with one to four internal states, the
   predictive information it holds and the fraction of arrivals it would be prepared
   for.  Saturating counters extend the picture to eight states as a lower bound.
3. What does variation alone give?  The predictive information held by structures
   whose transition tables are drawn at random.

Vocabulary used throughout
--------------------------
fuel form        which of two chemical forms the inflow delivers in an epoch (0 or 1)
fuel source      the fixed stochastic law that generates the sequence of fuel forms
hidden state     the state of the fuel source that is not directly visible in one form
structure        one replicator; it has `state_count` internal states
transition table next_state[state, fuel_form]: the internal state a structure moves to
                 after being exposed to a fuel form
prepared form    the fuel form a structure can capture in the coming epoch; it is fixed
                 by the structure's internal state before the fuel arrives

Convention of this design calculation, and its limit
----------------------------------------------------
Every table is scored for a structure started in internal state 0.  That is enough to
find the best table with a given number of states (any closed set of states can be
relabelled to contain state 0), and it defines what "a table drawn at random" holds here.
It is NOT the registered measurement: a live structure inherits its parent's internal
state and may occupy a closed set of states that state 0 never reaches, so the same table
can hold different amounts in different lineages.  The registered measurement scores each
structure in the closed class it actually occupies (prereg.md, "Observation").

Likewise the prepared fraction reported here assigns to each internal state whichever
prepared form captures more.  It is the most a table could capture, not what a structure
with given prepared forms does capture.

Timeline of one epoch (this fixes what "predictive" means here)
----------------------------------------------------------------
The structure is in internal state s, set by the fuel forms of earlier epochs only.
The fuel form x of this epoch then arrives.  Predictive information is the mutual
information between s and x, in bits: what the state held before arrival says about
what arrives.  The lead is one epoch.

Run:  python3 characterise_fuel_sources.py
Writes fuel_source_characterisation.json beside this file and prints the same tables.
"""

from __future__ import annotations

import itertools
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np

FUEL_FORM_COUNT = 2
LAZY_CHAIN_SQUARINGS = 30  # the lazy chain is raised to the power 2**30: far past any mixing time here
RANDOM_SEED_FOR_RANDOM_TABLES = 20261218
RANDOM_TABLES_PER_STATE_COUNT = 4000
PROPOSED_HIDDEN_REGIME_CANDIDATE_INDEX = 1  # switch probability 0.02, emission noise 0.25


@dataclass(frozen=True)
class FuelSource:
    """A fixed stochastic law for the sequence of fuel forms (a hidden Markov source).

    emission_probability[hidden_state, fuel_form]
        probability that the source, in this hidden state, delivers this fuel form.
    hidden_transition[hidden_state, fuel_form, next_hidden_state]
        probability of the next hidden state, given the present one and the form delivered.
    """

    name: str
    description: str
    emission_probability: np.ndarray
    hidden_transition: np.ndarray

    @property
    def hidden_state_count(self) -> int:
        return self.emission_probability.shape[0]


def no_structure_source() -> FuelSource:
    """Each epoch's fuel form is an independent fair coin: nothing to know."""
    return FuelSource(
        name="no_structure",
        description="independent fair fuel forms",
        emission_probability=np.array([[0.5, 0.5]]),
        hidden_transition=np.ones((1, FUEL_FORM_COUNT, 1)),
    )


def one_step_source(repeat_probability: float) -> FuelSource:
    """The fuel form repeats the previous epoch's form with a fixed probability.

    Everything knowable about the next form is in the last form: a structure that
    remembers one form holds all of it.
    """
    emission = np.eye(2)  # the hidden state is simply the form about to be delivered
    transition = np.zeros((2, FUEL_FORM_COUNT, 2))
    for form_now in range(2):
        transition[form_now, :, form_now] = repeat_probability
        transition[form_now, :, 1 - form_now] = 1.0 - repeat_probability
    return FuelSource(
        name="one_step",
        description=f"form repeats the previous form with probability {repeat_probability:.4f}",
        emission_probability=emission,
        hidden_transition=transition,
    )


def hidden_regime_source(regime_switch_probability: float, emission_noise: float) -> FuelSource:
    """A slowly switching regime sets which fuel form is usual; each delivery is noisy.

    The regime is not visible in any single delivery.  Remembering more deliveries
    locates the regime better, so there is more to know than one remembered form holds.
    """
    emission = np.array(
        [[1.0 - emission_noise, emission_noise], [emission_noise, 1.0 - emission_noise]]
    )
    transition = np.zeros((2, FUEL_FORM_COUNT, 2))
    for regime in range(2):
        transition[regime, :, regime] = 1.0 - regime_switch_probability
        transition[regime, :, 1 - regime] = regime_switch_probability
    return FuelSource(
        name="hidden_regime",
        description=(
            f"regime switches with probability {regime_switch_probability} per epoch; "
            f"a delivery differs from the regime's usual form with probability {emission_noise}"
        ),
        emission_probability=emission,
        hidden_transition=transition,
    )


def two_step_delay_source(repeat_probability: float) -> FuelSource:
    """The fuel form repeats the form of two epochs earlier with a fixed probability.

    The last form alone says nothing about the next.  The form before it says everything
    there is to know.  Hidden state = (form two epochs ago, form one epoch ago).
    """
    hidden_state_count = 4
    emission = np.zeros((hidden_state_count, FUEL_FORM_COUNT))
    transition = np.zeros((hidden_state_count, FUEL_FORM_COUNT, hidden_state_count))
    for form_two_ago, form_one_ago in itertools.product(range(2), repeat=2):
        hidden_state = 2 * form_two_ago + form_one_ago
        emission[hidden_state, form_two_ago] = repeat_probability
        emission[hidden_state, 1 - form_two_ago] = 1.0 - repeat_probability
        for form_now in range(2):
            transition[hidden_state, form_now, 2 * form_one_ago + form_now] = 1.0
    return FuelSource(
        name="two_step_delay",
        description=f"form repeats the form of two epochs earlier with probability {repeat_probability}",
        emission_probability=emission,
        hidden_transition=transition,
    )


def binary_entropy_bits(probability: float) -> float:
    if probability <= 0.0 or probability >= 1.0:
        return 0.0
    return float(-probability * np.log2(probability) - (1 - probability) * np.log2(1 - probability))


def mutual_information_bits(joint_probability: np.ndarray) -> np.ndarray:
    """Mutual information of a joint table [..., row, column], in bits."""
    row_marginal = joint_probability.sum(axis=-1, keepdims=True)
    column_marginal = joint_probability.sum(axis=-2, keepdims=True)
    product_of_marginals = row_marginal * column_marginal
    with np.errstate(divide="ignore", invalid="ignore"):
        log_ratio = np.where(joint_probability > 0, np.log2(joint_probability / product_of_marginals), 0.0)
    return (joint_probability * log_ratio).sum(axis=(-2, -1))


def conditional_mutual_information_bits(joint_by_condition: np.ndarray) -> np.ndarray:
    """I(row ; column | condition) for a joint table [..., condition, row, column], in bits."""
    condition_weight = joint_by_condition.sum(axis=(-2, -1), keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        joint_given_condition = np.where(condition_weight > 0, joint_by_condition / condition_weight, 0.0)
    information_given_condition = mutual_information_bits(joint_given_condition)
    return (condition_weight[..., 0, 0] * information_given_condition).sum(axis=-1)


def source_that_also_tracks_previous_form(source: FuelSource) -> FuelSource:
    """The same law, with the form delivered in the previous epoch added to the hidden state.

    New hidden state index = 2 * (old hidden state) + (previous fuel form).  The sequence of
    fuel forms is unchanged; this only lets a calculation condition on the previous form.
    """
    old_count = source.hidden_state_count
    emission = np.repeat(source.emission_probability, FUEL_FORM_COUNT, axis=0)
    transition = np.zeros((old_count * FUEL_FORM_COUNT, FUEL_FORM_COUNT, old_count * FUEL_FORM_COUNT))
    for hidden, previous_form, form_now, next_hidden in itertools.product(
        range(old_count), range(FUEL_FORM_COUNT), range(FUEL_FORM_COUNT), range(old_count)
    ):
        transition[
            hidden * FUEL_FORM_COUNT + previous_form, form_now, next_hidden * FUEL_FORM_COUNT + form_now
        ] = source.hidden_transition[hidden, form_now, next_hidden]
    return FuelSource(
        name=source.name,
        description=source.description,
        emission_probability=emission,
        hidden_transition=transition,
    )


def long_run_power_of_lazy_chain(chain: np.ndarray) -> np.ndarray:
    """Raise the lazy version of a Markov chain [..., from, to] to a very high power.

    The lazy chain stays put with probability one half and otherwise steps as the chain
    does.  It has the same long-run averages as the chain and always converges.  Rows are
    renormalised after each squaring: without that, rounding error in the row sums doubles
    at every squaring and shows up as spurious information of order 0.0001 bits.
    """
    lazy_chain = 0.5 * (chain + np.eye(chain.shape[-1]))
    for _ in range(LAZY_CHAIN_SQUARINGS):
        lazy_chain = lazy_chain @ lazy_chain
        lazy_chain = lazy_chain / lazy_chain.sum(axis=-1, keepdims=True)
    return lazy_chain


def stationary_hidden_distribution(source: FuelSource) -> np.ndarray:
    hidden_chain = np.einsum("hx,hxk->hk", source.emission_probability, source.hidden_transition)
    return long_run_power_of_lazy_chain(hidden_chain)[0]


def information_in_recent_forms(source: FuelSource, remembered_form_count: int) -> float:
    """I(last `remembered_form_count` fuel forms ; next fuel form), in bits, exactly.

    This is what a perfect record of that many forms would hold.  It is a ceiling for
    any structure whose state depends only on that many forms.
    """
    return _information_in_recent_forms(source, remembered_form_count, hidden_state_at_start_revealed=False)


def information_in_recent_forms_and_earlier_hidden_state(source: FuelSource, remembered_form_count: int) -> float:
    """As above, but the source's hidden state at the start of the remembered forms is revealed too.

    That hidden state screens off everything earlier, so this is an UPPER bound on what the
    whole past says about the next form.  information_in_recent_forms is a LOWER bound on
    the same quantity.  The truth lies between the two.
    """
    return _information_in_recent_forms(source, remembered_form_count, hidden_state_at_start_revealed=True)


def _information_in_recent_forms(
    source: FuelSource, remembered_form_count: int, hidden_state_at_start_revealed: bool
) -> float:
    # probability_of_history_and_hidden[history, hidden_state]: joint probability of a
    # particular record (recent forms, and the starting hidden state if revealed) and the
    # hidden state that follows it.
    stationary = stationary_hidden_distribution(source)
    if hidden_state_at_start_revealed:
        probability_of_history_and_hidden = np.diag(stationary)
    else:
        probability_of_history_and_hidden = stationary[np.newaxis, :]
    for _ in range(remembered_form_count):
        extended = np.einsum(
            "ih,hx,hxk->ixk",
            probability_of_history_and_hidden,
            source.emission_probability,
            source.hidden_transition,
        )
        probability_of_history_and_hidden = extended.reshape(-1, source.hidden_state_count)
    joint_history_and_next_form = probability_of_history_and_hidden @ source.emission_probability
    return float(mutual_information_bits(joint_history_and_next_form))


def all_transition_tables(state_count: int) -> np.ndarray:
    """Every transition table next_state[state, fuel_form] for a given number of states."""
    entry_count = state_count * FUEL_FORM_COUNT
    tables = np.array(list(itertools.product(range(state_count), repeat=entry_count)), dtype=np.int64)
    return tables.reshape(-1, state_count, FUEL_FORM_COUNT)


def saturating_counter_table(state_count: int) -> np.ndarray:
    """Form 1 moves the state up by one, form 0 moves it down by one, stopping at the ends."""
    table = np.zeros((state_count, FUEL_FORM_COUNT), dtype=np.int64)
    for state in range(state_count):
        table[state, 0] = max(state - 1, 0)
        table[state, 1] = min(state + 1, state_count - 1)
    return table


def joint_of_previous_form_state_and_arriving_form(source: FuelSource, transition_tables: np.ndarray) -> np.ndarray:
    """Long-run joint probability of (previous fuel form, internal state before arrival, arriving form).

    transition_tables has shape [table, state, fuel_form].  Every structure starts in
    state 0 (the convention of this design calculation; see the top of the file).  The
    long-run distribution is the limit reached from that start; a lazy version of the
    chain is used so that the limit exists even when the chain is periodic (the lazy
    chain has the same long-run average).
    """
    source = source_that_also_tracks_previous_form(source)
    table_count, state_count, _ = transition_tables.shape
    hidden_count = source.hidden_state_count
    pair_count = hidden_count * state_count  # a pair is (hidden state of the source, internal state)

    # step_probability[hidden, form, next_hidden]: the source delivers `form` and moves on.
    step_probability = source.emission_probability[:, :, np.newaxis] * source.hidden_transition

    pair_chain = np.zeros((table_count, pair_count, pair_count))
    table_index = np.arange(table_count)
    for hidden, state, form, next_hidden in itertools.product(
        range(hidden_count), range(state_count), range(FUEL_FORM_COUNT), range(hidden_count)
    ):
        next_state = transition_tables[:, state, form]
        np.add.at(
            pair_chain,
            (table_index, hidden * state_count + state, next_hidden * state_count + next_state),
            step_probability[hidden, form, next_hidden],
        )

    lazy_chain = long_run_power_of_lazy_chain(pair_chain)

    start = np.zeros(pair_count)
    start[np.arange(hidden_count) * state_count] = stationary_hidden_distribution(source)  # internal state 0
    long_run_pair_probability = np.einsum("p,tpq->tq", start, lazy_chain).reshape(
        table_count, hidden_count, state_count
    )
    joint_of_tracked_hidden_state_and_form = np.einsum(
        "ths,hx->thsx", long_run_pair_probability, source.emission_probability
    )
    # The tracked hidden state is 2 * (original hidden state) + (previous form): sum out the original.
    return joint_of_tracked_hidden_state_and_form.reshape(
        table_count, hidden_count // FUEL_FORM_COUNT, FUEL_FORM_COUNT, state_count, FUEL_FORM_COUNT
    ).sum(axis=1)


def summarise_tables(source: FuelSource, transition_tables: np.ndarray, batch_size: int = 8192) -> dict:
    """For each table (started in state 0), computed in batches:

    predictive_information_bits            I(state before arrival ; arriving form)
    information_beyond_last_form_bits      I(state before arrival ; arriving form | previous form):
                                           what the state adds to simply knowing the last form
    prepared_fraction_with_best_prepared_forms
                                           the fraction of arrivals captured if each internal state
                                           is given whichever prepared form captures more
    """
    predictive_information = []
    information_beyond_last_form = []
    prepared_fraction_with_best_prepared_forms = []
    for batch_start in range(0, len(transition_tables), batch_size):
        joint_with_previous_form = joint_of_previous_form_state_and_arriving_form(
            source, transition_tables[batch_start : batch_start + batch_size]
        )
        joint = joint_with_previous_form.sum(axis=1)
        predictive_information.append(mutual_information_bits(joint))
        information_beyond_last_form.append(conditional_mutual_information_bits(joint_with_previous_form))
        prepared_fraction_with_best_prepared_forms.append(joint.max(axis=-1).sum(axis=-1))
    return {
        "predictive_information_bits": np.concatenate(predictive_information),
        "information_beyond_last_form_bits": np.concatenate(information_beyond_last_form),
        "prepared_fraction_with_best_prepared_forms": np.concatenate(prepared_fraction_with_best_prepared_forms),
    }


def characterise(source: FuelSource, largest_exhaustive_state_count: int, largest_counter_state_count: int) -> dict:
    result: dict = {"name": source.name, "description": source.description}

    result["information_in_recent_forms_bits"] = {
        str(remembered): information_in_recent_forms(source, remembered) for remembered in range(0, 19)
    }
    result["whole_past_information_bits"] = {
        "lower_bound_from_last_18_forms": information_in_recent_forms(source, 18),
        "upper_bound_with_hidden_state_before_them_revealed": information_in_recent_forms_and_earlier_hidden_state(
            source, 18
        ),
        "held_by_last_form_alone": information_in_recent_forms(source, 1),
    }

    exhaustive = {}
    for state_count in range(1, largest_exhaustive_state_count + 1):
        tables = all_transition_tables(state_count)
        summary = summarise_tables(source, tables)
        prepared_fraction = summary["prepared_fraction_with_best_prepared_forms"]
        best_prepared = int(np.argmax(prepared_fraction))
        best_information = int(np.argmax(summary["predictive_information_bits"]))
        exhaustive[str(state_count)] = {
            "table_count": int(len(tables)),
            "largest_prepared_fraction": float(prepared_fraction[best_prepared]),
            "predictive_information_of_that_table_bits": float(summary["predictive_information_bits"][best_prepared]),
            "information_beyond_last_form_of_that_table_bits": float(
                summary["information_beyond_last_form_bits"][best_prepared]
            ),
            "that_table": tables[best_prepared].tolist(),
            "largest_predictive_information_bits": float(summary["predictive_information_bits"][best_information]),
            "largest_information_beyond_last_form_bits": float(summary["information_beyond_last_form_bits"].max()),
            "prepared_fraction_of_that_table": float(prepared_fraction[best_information]),
        }
    result["every_table_with_this_many_states"] = exhaustive

    counters = {}
    for state_count in range(1, largest_counter_state_count + 1):
        summary = summarise_tables(source, saturating_counter_table(state_count)[np.newaxis])
        counters[str(state_count)] = {
            "prepared_fraction_with_best_prepared_forms": float(summary["prepared_fraction_with_best_prepared_forms"][0]),
            "predictive_information_bits": float(summary["predictive_information_bits"][0]),
            "information_beyond_last_form_bits": float(summary["information_beyond_last_form_bits"][0]),
        }
    result["saturating_counter"] = counters

    random_generator = np.random.default_rng(RANDOM_SEED_FOR_RANDOM_TABLES)
    random_tables = {}
    for state_count in (1, 2, 4, 8, 16):
        tables = random_generator.integers(
            0, state_count, size=(RANDOM_TABLES_PER_STATE_COUNT, state_count, FUEL_FORM_COUNT)
        )
        summary = summarise_tables(source, tables, batch_size=500)
        information = summary["predictive_information_bits"]
        beyond_last_form = summary["information_beyond_last_form_bits"]
        random_tables[str(state_count)] = {
            "median_predictive_information_bits": float(np.median(information)),
            "mean_predictive_information_bits": float(np.mean(information)),
            "ninety_fifth_percentile_bits": float(np.percentile(information, 95)),
            "ninety_ninth_percentile_bits": float(np.percentile(information, 99)),
            "largest_bits": float(np.max(information)),
            "median_beyond_last_form_bits": float(np.median(beyond_last_form)),
            "ninety_ninth_percentile_beyond_last_form_bits": float(np.percentile(beyond_last_form, 99)),
            "largest_beyond_last_form_bits": float(np.max(beyond_last_form)),
        }
    result["tables_drawn_at_random"] = random_tables
    return result


def predicted_state_count_under_construction_cost(
    prepared_fraction_by_state_count: dict[int, float], cost_per_state: float
) -> dict:
    """Which number of states copies fastest when a copy costs (1 + cost_per_state * state_count).

    Copies per epoch are proportional to prepared_fraction / (1 + cost_per_state * state_count).
    """
    copy_rate = {
        state_count: fraction / (1.0 + cost_per_state * state_count)
        for state_count, fraction in prepared_fraction_by_state_count.items()
    }
    best_state_count = max(copy_rate, key=copy_rate.get)
    ranked = sorted(copy_rate.values(), reverse=True)
    return {
        "cost_per_state": cost_per_state,
        "fastest_copying_state_count": best_state_count,
        "relative_copy_rate_by_state_count": {str(k): v / copy_rate[1] for k, v in copy_rate.items()},
        "margin_over_runner_up": ranked[0] / ranked[1] - 1.0,
    }


def main() -> None:
    hidden_regime_candidates = [
        hidden_regime_source(regime_switch_probability=0.02, emission_noise=0.30),
        hidden_regime_source(regime_switch_probability=0.02, emission_noise=0.25),
        hidden_regime_source(regime_switch_probability=0.05, emission_noise=0.25),
        hidden_regime_source(regime_switch_probability=0.05, emission_noise=0.20),
    ]
    output: dict = {"hidden_regime_candidates": [], "controls": []}

    for source in hidden_regime_candidates:
        characterisation = characterise(source, largest_exhaustive_state_count=4, largest_counter_state_count=8)
        prepared_fraction_by_state_count = {
            int(k): v["largest_prepared_fraction"] for k, v in characterisation["every_table_with_this_many_states"].items()
        }
        for state_count_text, counter in characterisation["saturating_counter"].items():
            state_count = int(state_count_text)
            prepared_fraction_by_state_count[state_count] = max(
                prepared_fraction_by_state_count.get(state_count, 0.0),
                counter["prepared_fraction_with_best_prepared_forms"],
            )
        characterisation["best_known_prepared_fraction_by_state_count"] = {
            str(k): v for k, v in sorted(prepared_fraction_by_state_count.items())
        }
        characterisation["predicted_state_count"] = [
            predicted_state_count_under_construction_cost(prepared_fraction_by_state_count, cost_per_state)
            for cost_per_state in (0.005, 0.01, 0.02, 0.03, 0.04, 0.06, 0.08, 0.12)
        ]
        output["hidden_regime_candidates"].append(characterisation)

    # The proposal uses the second candidate (switch 0.02, noise 0.25).  The one_step control
    # is given the same repeat probability as that source shows between successive forms, so
    # that the two differ only in whether there is anything to know beyond the last form.
    proposed_hidden_regime = output["hidden_regime_candidates"][PROPOSED_HIDDEN_REGIME_CANDIDATE_INDEX]
    one_step_repeat_probability = proposed_hidden_regime["every_table_with_this_many_states"]["2"][
        "largest_prepared_fraction"
    ]
    control_sources = [
        no_structure_source(),
        one_step_source(repeat_probability=one_step_repeat_probability),
        two_step_delay_source(repeat_probability=0.8),
    ]
    for source in control_sources:
        output["controls"].append(
            characterise(source, largest_exhaustive_state_count=4, largest_counter_state_count=8)
        )

    output_path = Path(__file__).with_name("fuel_source_characterisation.json")
    output_path.write_text(json.dumps(output, indent=2))

    for characterisation in output["hidden_regime_candidates"] + output["controls"]:
        print("=" * 100)
        print(characterisation["name"], "|", characterisation["description"])
        recent = characterisation["information_in_recent_forms_bits"]
        print("  bits about the next form held by the last k forms:",
              "  ".join(f"k={k}:{recent[str(k)]:.4f}" for k in (0, 1, 2, 3, 4, 6, 8, 12, 18)))
        bounds = characterisation["whole_past_information_bits"]
        print(f"  whole past: between {bounds['lower_bound_from_last_18_forms']:.6f} and"
              f" {bounds['upper_bound_with_hidden_state_before_them_revealed']:.6f} bits;"
              f" last form alone {bounds['held_by_last_form_alone']:.6f}")
        print("  every table with n states: n, tables, largest prepared fraction (its bits), largest bits")
        for state_count, row in characterisation["every_table_with_this_many_states"].items():
            print(f"    n={state_count}  tables={row['table_count']:>6}  prepared={row['largest_prepared_fraction']:.4f}"
                  f" ({row['predictive_information_of_that_table_bits']:.4f} bits)"
                  f"  largest bits={row['largest_predictive_information_bits']:.4f}  table={row['that_table']}")
        print("  saturating counter: n, prepared fraction, bits")
        print("   ", "  ".join(f"n={k}:{v['prepared_fraction_with_best_prepared_forms']:.4f}/{v['predictive_information_bits']:.4f}"
                               for k, v in characterisation["saturating_counter"].items()))
        print("  tables drawn at random: n, median bits, mean bits, 95th percentile, largest")
        for state_count, row in characterisation["tables_drawn_at_random"].items():
            print(f"    n={state_count:>2}  median={row['median_predictive_information_bits']:.4f}"
                  f"  mean={row['mean_predictive_information_bits']:.4f}"
                  f"  p95={row['ninety_fifth_percentile_bits']:.4f}  max={row['largest_bits']:.4f}")
        for prediction in characterisation.get("predicted_state_count", []):
            print(f"  cost per state {prediction['cost_per_state']}: fastest-copying n ="
                  f" {prediction['fastest_copying_state_count']}"
                  f"  (margin over runner-up {100 * prediction['margin_over_runner_up']:.2f}%)")
    print("written:", output_path)


if __name__ == "__main__":
    main()
