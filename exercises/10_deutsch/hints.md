## Hint 1

`deutsch` needs four lines, and you have written three of them before. It is
`qc_flip` from exercise 09, with the oracle where the `z` used to be.

```python
qc.h(0)
# oracle goes here
qc.h(0)
qc.measure_all()
```

`is_balanced` needs one line. Exercise 02 showed you how to find the key with the
largest value.

## Hint 2

To insert one circuit into another:

```python
qc.compose(oracle, inplace=True)
```

`inplace=True` changes `qc` itself. Without it, `compose` returns a new circuit
and leaves `qc` as it was. Then every function looks constant.

Call `compose` exactly once. With two calls, the two sign flips undo each other,
and both balanced functions come back looking constant. Try it once on purpose,
to see what a wasted query costs.

For `is_balanced`, measuring `1` is the balanced verdict:

```python
max(counts, key=lambda outcome: counts[outcome]) == "1"
```

## Hint 3

```python
def deutsch(oracle: QuantumCircuit) -> QuantumCircuit:
    qc = QuantumCircuit(1)
    qc.h(0)
    qc.compose(oracle, inplace=True)
    qc.h(0)
    qc.measure_all()
    return qc


def is_balanced(counts: dict[str, int]) -> bool:
    return max(counts, key=lambda outcome: counts[outcome]) == "1"
```

Once it passes, look at the state right before the final Hadamard. Add these lines
at the end of `exercise.py`, then run it again:

```python
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
qc.h(0)
qc.compose(balanced_not(), inplace=True)
print(Statevector(qc))
```

Try a constant oracle too. For a constant oracle, the two amplitudes have the same
sign. For a balanced one, they have opposite signs. That relative sign is the
whole answer.
