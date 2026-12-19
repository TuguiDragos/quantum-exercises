# 03 - Your first circuit

In Qiskit, a quantum circuit is an object that you build up line by line. You create
it with a number of qubits, and each qubit is drawn as a wire. Then you call methods
on the circuit to add gates, the operations that act on the qubits.

```python
qc = QuantumCircuit(2)  # two qubits, no classical bits
qc.h(0)  # Hadamard on qubit 0
qc.cx(0, 1)  # controlled-NOT, control 0, target 1
```

This course starts with the Hadamard gate. It is the usual way to create a
superposition, a state that combines 0 and 1. Apply it to a qubit in state 0, and the
result is equally likely to be measured as 0 or as 1.

## Your task

In `exercise.py`, build a circuit with exactly one qubit and no classical bits.
Classical bits store measurement results, and this exercise has no measurement. Apply
a Hadamard gate to qubit 0, and leave the circuit in `qc`.

Do not add a measurement. This exercise looks at the circuit as a matrix. A
measurement cannot be undone, so it has no such matrix. Exercise 04 adds the
measurement.

## Run it

```bash
qx run 3
```

When your answer passes, the runner shows your circuit and the matrix it represents.

## What you should take away

The runner never compares your code with the solution as text. It builds the matrix
that your circuit represents. Then it compares that matrix with the matrix of a
Hadamard gate, using `Operator.equiv`.

`equiv` ignores global phase on purpose. A global phase is an overall factor, such
as -1 or `i`, that multiplies the whole matrix. If your matrix differs from the
Hadamard matrix only by such a factor, it still passes. No measurement can ever tell
those two circuits apart, so physics treats them as the same circuit. You will meet
global phase again in exercise 07.
