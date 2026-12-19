## Hint 1

Both circuits start the same way. First you need an even superposition of |0>
and |1>, starting from |0>. The usual gate for that is the one you used in
exercise 03.

After that, each circuit needs one more gate that changes only the |1> amplitude.

## Hint 2

Each of these single-qubit phase gates leaves the |0> amplitude alone. It multiplies
the |1> amplitude by a fixed number:

- `z` multiplies it by -1.
- `s` multiplies it by i.
- `t` multiplies it by e^(i pi/4).

You want a factor of `i` for `qc_a`, and a factor of `-1` for `qc_b`.

Check your work as you go. Add these lines at the bottom of `exercise.py`, then run
`qx run 7`:

```python
from qiskit.quantum_info import Statevector

print(Statevector(qc_a))
print(Statevector(qc_b))
```

The runner shows what your file prints, in a panel titled "output from your program".
Look at the amplitudes. The probabilities alone cannot tell the two targets apart,
because both give 0 and 1 half the time.

## Hint 3

```python
qc_a = QuantumCircuit(1)
qc_a.h(0)
qc_a.s(0)

qc_b = QuantumCircuit(1)
qc_b.h(0)
qc_b.z(0)
```

For `qc_b`, `qc_b.x(0)` followed by `qc_b.h(0)` lands on exactly the same state, so it
passes too.
