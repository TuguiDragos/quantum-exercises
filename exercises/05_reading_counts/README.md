# 05 - Reading counts out of a V2 result

You have a result object, and your counts are inside it. Getting them out is the step
where many tutorials written before 2024 lead you astray. They predate the V2
primitives, such as the `StatevectorSampler` from exercise 04. Qiskit 1.0 introduced
those primitives in February 2024.

The old way, from Qiskit 0.x tutorials:

```python
counts = result.get_counts()  # AttributeError on a V2 primitive result
```

Be precise about why that fails, because the method was never deleted. `get_counts()`
still works on the `Result` that you get from `backend.run(...).result()`, and this
project calls it on that path. What changed is the object in front of you. A V2
primitive hands back a `PrimitiveResult`. It works like a list, with one result per
circuit you submitted, and it has no `get_counts()` of its own.

The current way:

```python
counts = result[0].data.meas.get_counts()
```

That line walks three steps to reach your data, then makes one call to count it. It
is worth pulling the line apart instead of memorising it:

| Step | What it means |
|---|---|
| `result[0]` | pick the first circuit you submitted; V2 always runs a list |
| `.data` | open the bag of classical registers that circuit wrote to |
| `.meas` | the register named `meas`, which `measure_all()` created |
| `.get_counts()` | tally the raw per-shot bits into the dict you know |

## About that register name

The name `meas` has no special power. It is the name that `measure_all()` gives the
register it creates. If you build your own register with
`ClassicalRegister(2, "output")`, your data lives at `.output` instead.

When you are unsure, ask:

```python
list(result[0].data.keys())  # ['meas']
```

An empty list means that the circuit had no measurement. That is the trap from
exercise 04.

## Your task

Implement `read_counts` and `read_shots` in `exercise.py`. Each one takes a result:

- `read_counts(result)` returns the counts dict of the first circuit.
- `read_shots(result)` returns how many shots that circuit ran.

The runner calls them with results from three different circuits, with one, two and
three qubits. It builds every one of them with `measure_all()`.

## Run it

```bash
qx run 5
```

## What you should take away

`.get_counts()` is a convenience on top of the real data. The register keeps one
bitstring for every shot, in order, and the counts are a tally of that list. If you
ever need the outcome of each single shot, it is still in the same object. You might
want it to see whether results drift during a long run.
`result[0].data.meas.get_bitstrings()` returns that list.
