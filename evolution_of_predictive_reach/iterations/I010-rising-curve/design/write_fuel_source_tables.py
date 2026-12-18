"""Write fuel_source_tables.md from fuel_source_characterisation.json.

This only formats numbers that characterise_fuel_sources.py computed, plus one line of
arithmetic for the predicted copy rate.  It exists so that no number in the proposal is
typed by hand.

Run:  python3 write_fuel_source_tables.py
"""

from __future__ import annotations

import json
from pathlib import Path

DESIGN_FOLDER = Path(__file__).parent
SOURCE_ORDER = ["no_structure", "one_step", "two_step_delay", "hidden_regime"]
REMEMBERED_FORM_COUNTS_SHOWN = [0, 1, 2, 3, 4, 6, 8, 12, 18]
COSTS_PER_STATE_SHOWN = [0.01, 0.08]
CHOSEN_REGIME_SWITCH_PROBABILITY = "0.02"
CHOSEN_EMISSION_NOISE = "0.25"


def bits(value: float, decimals: int = 4) -> str:
    """Format a number of bits; a rounding residue below half the last digit prints as zero, never as -0."""
    if abs(value) < 0.5 * 10 ** (-decimals):
        value = 0.0
    return f"{value:.{decimals}f}"


def markdown_row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def markdown_rule(column_count: int) -> str:
    return "|" + " --- |" * column_count


def relative_copy_rate(prepared_fraction_by_state_count: dict[int, float], cost_per_state: float) -> dict[int, float]:
    """Copy rate relative to a one-state structure: prepared fraction / (1 + cost * states)."""
    one_state_rate = prepared_fraction_by_state_count[1] / (1.0 + cost_per_state)
    return {
        state_count: prepared_fraction / (1.0 + cost_per_state * state_count) / one_state_rate
        for state_count, prepared_fraction in prepared_fraction_by_state_count.items()
    }


def main() -> None:
    characterisation = json.loads((DESIGN_FOLDER / "fuel_source_characterisation.json").read_text())

    chosen_hidden_regime = next(
        candidate
        for candidate in characterisation["hidden_regime_candidates"]
        if f"probability {CHOSEN_REGIME_SWITCH_PROBABILITY} per epoch" in candidate["description"]
        and candidate["description"].endswith(f"probability {CHOSEN_EMISSION_NOISE}")
    )
    sources = {"hidden_regime": chosen_hidden_regime}
    for control in characterisation["controls"]:
        sources[control["name"]] = control

    lines: list[str] = []
    lines.append("# Fuel source tables for I010\n")
    lines.append(
        "Written by `write_fuel_source_tables.py` from `fuel_source_characterisation.json`, which "
        "`characterise_fuel_sources.py` computes by exact Markov-chain algebra. No population was run "
        "and nothing here is typed by hand.\n"
    )
    lines.append("The four fuel sources proposed:\n")
    for name in SOURCE_ORDER:
        lines.append(f"- `{name}`: {sources[name]['description']}")

    lines.append("\n## How much there is to know\n")
    lines.append("Bits that the last k fuel forms carry about the next one.\n")
    lines.append(markdown_row(["Source"] + [f"k={count}" for count in REMEMBERED_FORM_COUNTS_SHOWN]))
    lines.append(markdown_rule(len(REMEMBERED_FORM_COUNTS_SHOWN) + 1))
    for name in SOURCE_ORDER:
        bits_by_count = sources[name]["information_in_recent_forms_bits"]
        lines.append(
            markdown_row([f"`{name}`"] + [bits(bits_by_count[str(count)]) for count in REMEMBERED_FORM_COUNTS_SHOWN])
        )

    lines.append("\n## Bounds on what the whole past says about the next form\n")
    lines.append(
        "The last 18 forms give a lower bound. Revealing the source's hidden state just before those 18 forms "
        "gives an upper bound, because that state screens off everything earlier. \"Beyond the last form\" is "
        "the bound minus what the last form alone holds.\n"
    )
    lines.append(markdown_row(["Source", "Lower bound", "Upper bound", "Last form alone", "Beyond the last form, at most"]))
    lines.append(markdown_rule(5))
    for name in SOURCE_ORDER:
        bounds = sources[name]["whole_past_information_bits"]
        upper = bounds["upper_bound_with_hidden_state_before_them_revealed"]
        lines.append(
            markdown_row(
                [
                    f"`{name}`",
                    bits(bounds["lower_bound_from_last_18_forms"], 6),
                    bits(upper, 6),
                    bits(bounds["held_by_last_form_alone"], 6),
                    bits(upper - bounds["held_by_last_form_alone"], 6),
                ]
            )
        )

    lines.append("\n## What a structure with a given number of internal states can hold\n")
    lines.append(
        "Every transition table was examined for one to four states, each scored for a structure started in "
        "internal state 0 and with the better prepared form assigned to each state (the convention of the "
        "design calculation; the registered measurement differs, see `prereg.md`). Each cell gives the largest "
        "fraction of arrivals a structure with that many states can be prepared for and, in brackets, the "
        "predictive information in bits of the table that achieves it, then the part of it that goes beyond "
        "what the last form alone would give. In every cell that table also holds the most predictive "
        "information of any table with that many states (checked when this file is written).\n"
    )
    lines.append(markdown_row(["Source", "1 state", "2 states", "3 states", "4 states"]))
    lines.append(markdown_rule(5))
    for name in SOURCE_ORDER:
        by_state_count = sources[name]["every_table_with_this_many_states"]
        cells = []
        for state_count in ("1", "2", "3", "4"):
            entry = by_state_count[state_count]
            bits_of_best_prepared = max(entry["predictive_information_of_that_table_bits"], 0.0)
            assert abs(bits_of_best_prepared - entry["largest_predictive_information_bits"]) < 5e-5, (name, state_count)
            bits_beyond_last_form = max(entry["information_beyond_last_form_of_that_table_bits"], 0.0)
            cells.append(
                f"{entry['largest_prepared_fraction']:.4f} ({bits(bits_of_best_prepared)}; {bits(bits_beyond_last_form)})"
            )
        lines.append(markdown_row([f"`{name}`"] + cells))

    lines.append(
        "\nSaturating counters (one state up for form 1, one state down for form 0, stopping at the ends) give a "
        "lower bound for more states. Same layout: prepared fraction (bits; bits beyond the last form). In `hidden_regime` the counter equals "
        "the best of all tables for one to four states.\n"
    )
    counter_state_counts = [str(count) for count in range(1, 9)]
    lines.append(markdown_row(["Source \\ states"] + counter_state_counts))
    lines.append(markdown_rule(9))
    for name in ("hidden_regime", "two_step_delay", "one_step"):
        counters = sources[name]["saturating_counter"]
        lines.append(
            markdown_row(
                [f"`{name}`"]
                + [
                    f"{counters[count]['prepared_fraction_with_best_prepared_forms']:.4f} "
                    f"({bits(counters[count]['predictive_information_bits'])}; "
                    f"{bits(counters[count]['information_beyond_last_form_bits'])})"
                    for count in counter_state_counts
                ]
            )
        )

    lines.append("\n## What variation alone gives\n")
    lines.append(
        "Predictive information in bits of 4,000 transition tables drawn uniformly at random and started in state 0, "
        "for each number of states, and the part beyond the last form.\n"
    )
    lines.append(
        markdown_row(
            [
                "Source",
                "States",
                "Median",
                "Mean",
                "99th percentile",
                "Largest",
                "Beyond last form: median",
                "Beyond last form: 99th percentile",
                "Beyond last form: largest",
            ]
        )
    )
    lines.append(markdown_rule(9))
    for name in SOURCE_ORDER[1:]:
        for state_count in ("2", "4", "8", "16"):
            entry = sources[name]["tables_drawn_at_random"][state_count]
            lines.append(
                markdown_row(
                    [
                        f"`{name}`",
                        state_count,
                        bits(entry["median_predictive_information_bits"]),
                        bits(entry["mean_predictive_information_bits"]),
                        bits(entry["ninety_ninth_percentile_bits"]),
                        bits(entry["largest_bits"]),
                        bits(entry["median_beyond_last_form_bits"]),
                        bits(entry["ninety_ninth_percentile_beyond_last_form_bits"]),
                        bits(entry["largest_beyond_last_form_bits"]),
                    ]
                )
            )

    lines.append("\n## Predicted copy rate by number of states\n")
    lines.append(
        "Copies per epoch are proportional to (prepared fraction) / (1 + cost per state × number of states). "
        "Shown relative to a one-state structure, using the best known table for each number of states: all "
        "tables up to four states, counters beyond that for `hidden_regime`.\n"
    )
    best_prepared_fraction = {
        "hidden_regime": {
            int(count): value for count, value in chosen_hidden_regime["best_known_prepared_fraction_by_state_count"].items()
        },
        "two_step_delay": {
            int(count): entry["largest_prepared_fraction"]
            for count, entry in sources["two_step_delay"]["every_table_with_this_many_states"].items()
        },
        "one_step": {
            int(count): entry["largest_prepared_fraction"]
            for count, entry in sources["one_step"]["every_table_with_this_many_states"].items()
        },
    }
    lines.append(markdown_row(["Source", "Cost per state"] + counter_state_counts))
    lines.append(markdown_rule(10))
    for name, prepared_fraction_by_state_count in best_prepared_fraction.items():
        for cost_per_state in COSTS_PER_STATE_SHOWN:
            rates = relative_copy_rate(prepared_fraction_by_state_count, cost_per_state)
            lines.append(
                markdown_row(
                    [f"`{name}`", str(cost_per_state)]
                    + [f"{rates[int(count)]:.4f}" if int(count) in rates else "" for count in counter_state_counts]
                )
            )
    lines.append(
        "\nFor `two_step_delay` and `one_step` the first table shows that four and two states respectively already "
        "hold all there is to know, so every further state lowers the copy rate.\n"
    )

    (DESIGN_FOLDER / "fuel_source_tables.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
