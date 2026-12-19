"""Exercise 02 - counts is just a dictionary.

Fill in the TODOs, then run:  qx run 2
"""


def total_shots(counts: dict[str, int]) -> int:
    """Return how many shots produced this result.

    Return 0 for an empty dict.
    For example, total_shots({"00": 500, "11": 524}) returns 1024.
    """
    # TODO: return the sum of the values.
    return 0


def most_common(counts: dict[str, int]) -> str:
    """Return the outcome that occurred most often.

    `counts` always has at least one entry, and there is never a tie.
    For example, most_common({"00": 500, "11": 524}) returns "11".
    """
    # TODO: return the key whose value is the largest.
    return ""


def outcome_probabilities(counts: dict[str, int]) -> dict[str, float]:
    """Return the share of the shots for each outcome.

    `counts` always has at least one entry and at least one shot.
    For example, outcome_probabilities({"0": 750, "1": 250}) returns {"0": 0.75, "1": 0.25}.
    """
    # TODO: build a new dict mapping each outcome to count / total.
    return {}
