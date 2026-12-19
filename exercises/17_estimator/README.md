# 17 - The Estimator, and what it returns

Until now, when you measured a circuit, you got counts back. You ran the
circuit, shots came back, and you counted them. That is the job of the Sampler.
It answers one question: which outcomes come out, and how often.

The Sampler is one of the two Qiskit primitives. A primitive is the simplest
building block for running circuits. The other primitive is the Estimator, and
it is the subject of this exercise. The IBM documentation names the two most
common tasks for quantum computers: sampling quantum states and calculating
expectation values. The Estimator does the second task.

## What an expectation value is

Pick something you can measure, and give each outcome a number. The expectation
value is the average of that number over all the shots. The thing you measure is
called an observable.

The simplest observable is `Z`. It gives +1 for outcome `0` and -1 for outcome
`1`. So its average is

```
<Z> = P(0) * (+1) + P(1) * (-1) = P(0) - P(1)
```

Here `P(0)` is the probability of outcome `0`, and `P(1)` is the probability of
outcome `1`. The result is a single number. It says where the qubit sits between
`|0>`, at +1, and `|1>`, at -1:

```
state    P(0)   P(1)    <Z>
|0>       1      0      +1
|1>       0      1      -1
|+>      0.5    0.5       0
```

For `|+>`, `<Z> = 0` still carries information. It says that the two outcomes
cancel exactly, and that is a strong claim.

## Why a separate primitive

You could sample and average the outcomes yourself. In this exercise you will,
to show that the two routes agree. The Estimator exists because, on real
hardware, it does more than divide. It breaks an observable into measurements
that the device can perform, runs them, and combines the results. The more Pauli
terms an observable has, the more this bookkeeping matters. A Pauli term is a
string of the single-qubit operators `I`, `X`, `Y` and `Z`, one per qubit, such
as `ZX`.

In Qiskit, you can write an observable as a `SparsePauliOp`, a weighted sum of
Pauli terms:

```python
from qiskit.quantum_info import SparsePauliOp

SparsePauliOp("Z")
```

A run looks like a Sampler run, except that each item in the list is a
`(circuit, observable)` pair instead of a bare circuit:

```python
result = StatevectorEstimator().run([(circuit, observable)]).result()
value = float(result[0].data.evs)
```

The value is in `.evs`, which holds the expectation values. It is not in
`.meas`, because nothing was measured into a classical register.

So do not call `measure_all()` on a circuit you hand to the Estimator. The
observable already says what to measure. The `StatevectorEstimator` in this
exercise stops with an error if the circuit contains a measurement. The IBM
Estimator for real hardware ignores such measurements.

`evs` comes back as a NumPy array that holds one number, not as a Python
`float`. It prints the same and compares the same. Wrapping it in `float()`
still gives you a plain number, which keeps the rest of your code predictable.

## Your task

1. `observable_z`: the `Z` observable on one qubit.
2. `expectation(circuit, observable)`: the expectation value, returned as a
   plain `float`.
3. `z_from_counts(counts)`: the same number, worked out from a counts dict.

The third one is the point of the exercise: two routes, one number.

The runner tests `expectation` with `Z` on circuits made of one `ry` gate, at
several angles. It also tests it once with the `X` observable, so your function
must use the observable it is given.

## Run it

```bash
qx run 17
```
