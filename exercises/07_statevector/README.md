# 07 - States, amplitudes, and global phase

Counts tell you what came out. A statevector tells you what the machine had before
you looked: one amplitude for each possible outcome. In a simulation you can inspect
it directly. That makes it the best debugging tool you have, and real hardware cannot
show it to you.

```python
from qiskit.quantum_info import Statevector

Statevector(qc)  # the state this circuit prepares, starting from |0...0>
```

## Your task

Build two circuits. Each one starts from |0>:

- `qc_a` must prepare `(|0> + i|1>) / sqrt(2)`.
- `qc_b` must prepare `(|0> - |1>) / sqrt(2)`.

Here `i` is the imaginary unit, the number whose square is -1.

You will want these gates:

- `h` puts a qubit into an even superposition.
- `z` flips the sign of the `|1>` amplitude.
- `s` multiplies the `|1>` amplitude by `i`.

## Why the runner uses `equiv` instead of `==`

Suppose you build `(|0> + i|1>)/sqrt(2)`, and your neighbour builds
`(i|0> - |1>)/sqrt(2)`. Every amplitude differs, by a factor of `i` throughout. So
`==` says that these are different states.

Physically, they are the same state. No measurement anywhere can ever tell them apart.
Multiplying the whole state by a number of magnitude 1 changes nothing you can
observe. The Born rule squares magnitudes, and `|i|^2 = 1`. That overall factor is
called the global phase, and it has no physical meaning.

So the runner compares states with `Statevector.equiv`, which ignores global phase:

```python
Statevector(qc).equiv(target)  # True up to global phase
Statevector(qc) == target  # False if the phases differ
```

A relative phase is a different matter. It sits between one amplitude and another
inside the same state. A relative phase is real, and it shows up as soon as you make
the parts interfere. It is exactly what separates `qc_a` from `qc_b`. Measured
directly, each of them gives 0 and 1 half the time. Add one more `h` gate at the end,
and `qc_b` gives 1 every time. `qc_a` still gives 0 and 1 half the time.

## Run it

```bash
qx run 7
```
