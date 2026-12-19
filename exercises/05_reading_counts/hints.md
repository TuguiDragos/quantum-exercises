## Hint 1

Each function fits on one line, and neither needs a loop.

Build the expression from left to right. Print what you have at each step if it
helps:

```python
result  # PrimitiveResult
result[0]  # SamplerPubResult, your one circuit
result[0].data  # DataBin, the bag of classical registers
```

## Hint 2

From the `DataBin`, reach the register by its name. `measure_all()` named it `meas`,
so `result[0].data.meas` gives you a `BitArray`.

A `BitArray` holds one bitstring per shot. Two things on it are useful here:

- `.get_counts()` tallies those bitstrings into a dict.
- `.num_shots` says how many shots there are. It is an attribute, so it takes no
  parentheses.

If you get `AttributeError: 'DataBin' object has no attribute ...`, you guessed the
register name wrong. Run `list(result[0].data.keys())` to see the real one.

## Hint 3

```python
def read_counts(result):
    return result[0].data.meas.get_counts()


def read_shots(result):
    return result[0].data.meas.num_shots
```

For the second function, `sum(read_counts(result).values())` works as well.
