# 08 - Gates are matrices

Every gate is a unitary matrix. Unitary means two useful things: the total
probability always stays exactly 1, and the gate can always be undone.

A circuit made of gates has a matrix too: the product of its gate matrices. The
gate you apply last stands leftmost in that product. Qiskit works out the product
for you:

```python
from qiskit.quantum_info import Operator

Operator(qc).data  # the matrix, as a numpy array
Operator(qc).is_unitary()  # True for a circuit of gates alone
```

Reading this matrix is what turns "I followed a tutorial" into "I know what my
circuit does".

## Your task

Build a two-qubit circuit whose matrix is the controlled-Z gate, or CZ for short.
Use only `h` and `cx` gates.

CZ flips the sign of the `|11>` component and leaves the other three alone:

```
CZ = diag(1, 1, 1, -1)
```

Here `diag` means a matrix with these four numbers on its diagonal and zeros
everywhere else.

Qiskit has a `qc.cz(0, 1)` method, and this exercise forbids it. The checker
accepts only `h` and `cx`, plus `barrier`, which leaves the matrix unchanged.

The point is to discover that CZ and CNOT are the same gate wearing a different
hat. CNOT is the `cx` gate: it flips its target qubit when its control qubit
is 1. A Hadamard on the target, before and after a CNOT, turns one gate into
the other.

Three gates are enough.

## The endianness trap

Endianness is the order in which you number the bits of a string.

A 4x4 matrix has one row and one column for each basis state. They come in the
order `|00>, |01>, |10>, |11>`. Qiskit writes those labels little-endian: the
rightmost character is qubit 0.

So `|01>` means that qubit 1 is in state 0 and qubit 0 is in state 1. Many
textbooks use the opposite order. The mismatch is a common source of confusion,
because your matrix can then look as if its qubits were swapped. Exercise 11
makes you use the rule for real.

For controlled-Z the order happens not to matter, because CZ treats its two
qubits the same way. That is a small mercy, and it will not last.

## Run it

```bash
qx run 8
```
