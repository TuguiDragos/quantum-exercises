# 13 - Code from 2021 that no longer runs

This exercise may save you more time than any other in the course.

Search for a Qiskit tutorial, and much of what you find was written before 2024.
A lot of that code no longer runs. You will get an `ImportError` about `execute`
or `Aer`. If you do not know what changed, it is hard to tell whether the tutorial
is broken or you are.

The tutorial is broken. Here is how to fix it.

## What changed

Qiskit 1.0 came out in February 2024, and it removed many names that older code
relies on. Qiskit 2.x did not bring them back. The first five rows of this table
are names that no longer exist. The last row is a change in the kind of result
you get back.

| 2021 code | Qiskit 2.x |
|---|---|
| `from qiskit import execute` | removed; use a primitive (this exercise), or `transpile` plus `backend.run` on a local simulator |
| `from qiskit import Aer` | separate package: `from qiskit_aer import AerSimulator` |
| `from qiskit import IBMQ` | `from qiskit_ibm_runtime import QiskitRuntimeService` |
| `from qiskit import BasicAer` | `qiskit.providers.basic_provider` |
| `qiskit.opflow` | `qiskit.quantum_info` for operators and states, and the Estimator primitive for expectation values |
| `result.get_counts()` | on a primitive result: `result[0].data.<register>.get_counts()` |

A primitive is a standard Qiskit interface for running circuits. The Sampler
primitive gives you measurement results, and the Estimator primitive gives you
expectation values.

`IBMQ` came from a separate package, `qiskit-ibmq-provider`, which IBM no longer
supports.

## Your task

`exercise.py` contains a real piece of 2021 code. Run it once before you change
anything, to see how the runner reports the failure:

```bash
qx run 13
```

Then update it so that it does the same thing on Qiskit 2.x:

- Keep the same circuit: a Bell state on two qubits, measured into two classical
  bits.
- Keep 1024 shots.
- Leave the finished V2 result in `result`.
- Leave the counts dictionary in `counts`.

A V2 result is what the current primitives return. It works like a list, with one
entry for each circuit you ran. Read `counts` out of `result`, because the runner
checks that the two match.

## The register name, again

The original code builds `QuantumCircuit(2, 2)`. That constructor names its
classical register `c`. The name `meas` comes from `measure_all()`, and this code
never calls it.

So the counts live at `result[0].data.c.get_counts()`.

If you are ever unsure, do not guess. Ask the result:

```python
list(result[0].data.keys())  # ['c']
```

## Which replacement to pick

`execute()` did two jobs in one call. First it transpiled the circuit, which
means rewriting it into the gates a particular backend can run. Then it ran the
circuit. The modern replacements keep those two steps apart, so you can see each
one.

For a local simulation like this one, `StatevectorSampler` from
`qiskit.primitives` is the shortest path, and it needs no extra package. You ran
it in exercise 04 and read its results in exercise 05.

Both replacements are current, and this exercise asks for the primitive: `result`
has to be a V2 result, indexed per circuit. The other route, `transpile` plus
`backend.run()`, still works on local simulators such as `AerSimulator`. Real IBM
hardware no longer accepts `backend.run()`, so there you use a primitive as well.

Exercise 14 writes the transpile step out by hand, because real hardware runs
only circuits already rewritten for it.
