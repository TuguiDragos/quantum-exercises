# 04 - Measurement, or the result is empty

Exercise 03 built a circuit and looked at its matrix. That view shows everything at
once, and no experiment ever gives it to you.

To get numbers out of a circuit, you have to measure it. A measurement is a different
kind of step from a gate. It is irreversible: the quantum state stops being a
superposition. For one qubit, it leaves one classical bit, a plain 0 or 1 that you can
print. Every gate before the measurement can be undone, and the measurement cannot.

## The trap in this exercise

If you forget the measurement, Qiskit raises no error. It runs your circuit and hands
back a result with no data in it. It also shows a warning that is easy to scroll
past:

> UserWarning: One of your circuits has no output classical registers and so the
> result will be empty. Did you mean to add measurement instructions?

Then you spend twenty minutes wondering where your counts went. It is worth meeting
this trap once, on purpose, in an exercise that tells you what happened.

## Your task

In `exercise.py`:

1. Add a measurement to the circuit.
2. Run the circuit with the sampler for `SHOTS` shots, and put the finished result in
   `result`.

A sampler runs your circuit many times and records what each measurement gave. Here
it is `StatevectorSampler`, which simulates the circuit on your own computer. It is
one of the V2 primitives, a way to run circuits that Qiskit introduced in
version 1.0. Two details of the V2 primitives catch many people:

- `sampler.run(...)` takes a list of circuits. `run(qc)` fails, and `run([qc])` works.
- `sampler.run(...)` returns a job, a handle on work that may still be running. You
  still have to ask the job for its result.

Pass `shots=SHOTS` as well. Without it, the sampler uses its default of 1024 shots,
and the check fails because it expects 2048.

The runner then checks that the counts come from your circuit. It also checks that 0
and 1 each show up about half the time.

## Run it

```bash
qx run 4
```

## What you should take away

`qc.measure_all()` is the quick way to measure every qubit. It adds a classical
register, a group of classical bits, with one bit per qubit. Then it measures each
qubit into its own bit. The register it creates is named `meas`. That name matters in
exercise 05, when you go looking for your data.
