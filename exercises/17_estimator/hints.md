## Hint 1

`SparsePauliOp` takes the Pauli as a plain string, the same way `QuantumCircuit`
takes a number of qubits:

```python
observable_z = SparsePauliOp("Z")
```

For `expectation`, look at the shape of the Sampler call you already know. The
Estimator call has the same shape, except that each item in the list is a
`(circuit, observable)` tuple instead of a bare circuit.

## Hint 2

Here is the Estimator call in full:

```python
result = StatevectorEstimator().run([(circuit, observable)]).result()
```

`result[0]` picks your one pair, the same way `result[0]` picked your one
circuit with the Sampler. From there, the value is in `.data.evs`, not in
`.data.meas`. Nothing was measured into a classical register, so there is no
register name to use.

For `z_from_counts`, write down what you are averaging. Each `"0"` shot adds +1,
each `"1"` shot adds -1, and you divide by the total number of shots.

## Hint 3

```python
observable_z = SparsePauliOp("Z")


def expectation(circuit, observable):
    result = StatevectorEstimator().run([(circuit, observable)]).result()
    return float(result[0].data.evs)


def z_from_counts(counts):
    shots = sum(counts.values())
    return (counts.get("0", 0) - counts.get("1", 0)) / shots
```

Use `counts.get("0", 0)`, not `counts["0"]`. An outcome that never occurred is
missing from the dict. It is not stored with a count of zero. Exercise 02 showed
you the `KeyError` that a missing key raises, and exercise 15 showed you this
exact case.
