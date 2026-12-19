## Hint 1

You need two lines, one for each TODO.

`QuantumCircuit(1)` and `QuantumCircuit(1, 1)` are both valid Python, but they build
different circuits. The second argument is the number of classical bits, and this
exercise wants none.

## Hint 2

Gate methods on a circuit have short lowercase names, taken from the gate itself:

- `qc.h(0)`: Hadamard
- `qc.x(0)`: NOT
- `qc.z(0)`: phase flip
- `qc.cx(0, 1)`: controlled-NOT

These methods change the circuit in place, so you call `qc.h(0)` on its own line.
Writing `qc = qc.h(0)` would throw your circuit away. The call returns an
`InstructionSet`, a small record of the gate it added, and that would replace `qc`.

## Hint 3

```python
from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.h(0)
```
