## Hint 1

Two built-in functions and one piece of syntax do almost all the work here: `sum`,
`max` and a dict comprehension.

For `total_shots`, remember that a dict has three views: `.keys()`, `.values()` and
`.items()`. You want the one that holds the numbers.

## Hint 2

On its own, `max(counts)` compares the keys as strings and returns the one that sorts
last. You need to rank the outcomes by their counts instead. `max` takes a `key=`
argument that tells it what to rank by:

```python
max(counts, key=lambda outcome: counts[outcome])
```

A `lambda` is a small function written in one line. This one takes an outcome and
returns its count. Read the whole line as: go through the outcomes, and rank each one
by the number it maps to.

For the probabilities, a dict comprehension has the shape
`{k: f(v) for k, v in counts.items()}`.

## Hint 3

```python
def total_shots(counts):
    return sum(counts.values())


def most_common(counts):
    return max(counts, key=lambda outcome: counts[outcome])


def outcome_probabilities(counts):
    shots = total_shots(counts)
    return {outcome: count / shots for outcome, count in counts.items()}
```

Divide with `/`. The `//` operator is floor division: it rounds the result down to a
whole number. With it, every probability below 1 would come back as 0.
