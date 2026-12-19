# 02 - Counts is just a dictionary

When you sample a circuit in this course, you end up with counts in this shape:

```python
{"00": 508, "11": 516}
```

This is a counts dictionary. A shot is one run of the circuit, which ends in one
measured outcome. The keys are the outcomes, written as strings of bits. The values
say how many shots produced each outcome. That is the whole data structure, and there
is no quantum magic in it.

A common stumbling block in the first week has nothing to do with superposition. You
write `counts[0]` and get a `KeyError`. A list finds items by position, such as `0`.
A dict finds them by key, and here every key is a string such as `"00"`.

## Your task

Implement three functions in `exercise.py`:

| Function | Returns |
|---|---|
| `total_shots(counts)` | how many shots produced this result |
| `most_common(counts)` | the outcome that occurred most often |
| `outcome_probabilities(counts)` | `{outcome: estimated probability}` |

What the runner expects:

- `total_shots({})` returns 0, because an empty result has no shots.
- `most_common` always gets at least one outcome and never a tie, so there is one
  right answer.
- `outcome_probabilities` returns the same keys as its input. Each count becomes its
  share of the shots.

The runner calls your functions with several different dictionaries, so a hardcoded
answer will not pass. Later exercises use these three ideas again and again.

## Run it

```bash
qx run 2
```

## What you should take away

`outcome_probabilities` does real physics in a few lines of Python. Dividing a count
by the number of shots is how you estimate a probability from a finite sample. It is
also why your numbers rarely come out at exactly 0.5. You estimate each probability
from samples, and you never read it straight off the state.
