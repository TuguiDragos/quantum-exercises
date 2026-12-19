## Hint 1

The first TODO is a single method call on `qc`, with no arguments. Its name says what
it does: it measures all the qubits.

The second TODO is one line with three parts: run, wait, assign.

## Hint 2

Build the run from the inside out:

```python
sampler.run([qc], shots=SHOTS)  # a job, still not the answer
sampler.run([qc], shots=SHOTS).result()  # the answer
```

`.result()` waits until the job is done, then hands you its result.

The square brackets matter. V2 primitives are built to take many circuits in one
call. So the argument is always a list, even when it holds only one circuit.

## Hint 3

```python
qc.measure_all()

sampler = StatevectorSampler(seed=1234)
result = sampler.run([qc], shots=SHOTS).result()
```

The `sampler` line is already in your file, so you do not need to add it again.

To see the trap for yourself, comment out `qc.measure_all()` and run the exercise
again. Qiskit raises no error. It shows a warning and returns an empty result, and the
runner tells you that your circuit has no measurement.
