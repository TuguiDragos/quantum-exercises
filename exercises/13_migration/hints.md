## Hint 1

Work from top to bottom.

On the import line, keep `QuantumCircuit` and drop `Aer` and `execute`. In their
place, import the sampler you ran in exercise 04.

Then the last four lines shrink to three: create a sampler, run the circuit and
keep the result, then read the counts.

## Hint 2

The shape you are aiming for:

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

...

sampler = StatevectorSampler()
result = sampler.run([qc], shots=SHOTS).result()
counts = result[0].data.???.get_counts()
```

For the `???`: the circuit is `QuantumCircuit(2, 2)`, so its constructor created
the register, and `measure_all()` played no part. The name is not `meas`. Print
`list(result[0].data.keys())` and read the name off.

There is no `backend` variable any more. `StatevectorSampler` simulates the
circuit itself, so you have no backend to choose or fetch.

## Hint 3

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

SHOTS = 1024

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

sampler = StatevectorSampler()
result = sampler.run([qc], shots=SHOTS).result()
counts = result[0].data.c.get_counts()
```

`AerSimulator` from `qiskit_aer` is a valid migration in general. This exercise
rejects it, because it puts you on the `backend.run()` path. That result carries
its own `get_counts()`, without the per-circuit indexing this exercise asks for.
The `backend.run()` path still works on local simulators, and exercise 14 uses it
when it falls back to a simulator. Here the sampler is both the shorter road and
the one being taught.
