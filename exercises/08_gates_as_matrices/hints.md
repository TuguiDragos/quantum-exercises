## Hint 1

A CNOT applies an X to the target qubit when the control qubit is 1. X is the
NOT gate: it swaps 0 and 1. You want a gate that applies a Z to the target when
the control is 1. Z leaves |0> alone and flips the sign of |1>.

So the whole task comes down to one step: turning an X into a Z.

## Hint 2

The Hadamard gate swaps the roles of X and Z. In symbols:

```
H X H = Z
```

So put the target qubit of your CNOT between two Hadamards. The X that the CNOT
applies then acts as a Z.

That means one `h` before the `cx` and one after it, both on the target qubit.
Hadamards on the control qubit give a different matrix.

Watch the matrix change as you experiment:

```bash
uv run python -c "
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
qc = QuantumCircuit(2); qc.cx(0,1)
print(Operator(qc).data.real)
"
```

That command works in a clone of the repository, where uv finds the project
environment. Anywhere else, such as a course folder made by `qx init`, start it
with `uv run --with quantum-exercises python` instead.

## Hint 3

```python
qc = QuantumCircuit(2)
qc.h(1)
qc.cx(0, 1)
qc.h(1)
```

CZ treats both of its qubits the same way. So `qc.h(0); qc.cx(1, 0); qc.h(0)`
gives the same matrix and passes too.
