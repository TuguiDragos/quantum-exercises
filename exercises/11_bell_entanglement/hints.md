## Hint 1

For the circuit: exercise 03 gave you the gate that creates a superposition.
Exercise 08 used the controlled gate that flips a target qubit when its control
qubit is 1. You need one of each, in that order.

For `label_q0_only`: write the two characters down. Then work out which end of
the string belongs to qubit 0. The README has a diagram.

## Hint 2

The circuit is:

```python
qc.h(0)  # qubit 0 into superposition
qc.cx(0, 1)  # qubit 1 flips when qubit 0 is 1
```

The `cx` is what entangles the two qubits and ties them together. Without it,
qubit 1 is never touched. It stays `0`, you see only `00` and `01`, and knowing
one qubit tells you nothing about the other.

Be clear about what `cx` does not do here. Qubit 0 has no definite value when
`cx` runs, so nothing gets copied onto qubit 1. No quantum operation can make a
perfect copy of an unknown state. That rule is the no-cloning theorem.

For the bitstring: qubit 0 is the rightmost character. So "qubit 0 is 1" means
the right character is `1`, and "qubit 1 is 0" means the left character is `0`.

For the impossible outcomes: the state is a superposition of `|00>` and `|11>`
only. Those are the outcomes you get. List the other two.

## Hint 3

```python
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)

label_q0_only = "01"

impossible_outcomes = {"01", "10"}
```

Yes, `"01"` appears in both answers, with two different meanings. In
`label_q0_only` it answers a question about bit order. In `impossible_outcomes`
it answers a physics question: which results the state can produce.
