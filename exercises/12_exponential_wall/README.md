# 12 - Why the simulator runs out

Everything you have run so far ran on your laptop. That should bother you.

People build huge refrigerators that cool quantum chips to about 15 millikelvin.
That is fifteen thousandths of a degree above absolute zero. They would not
bother if a laptop could do the same job. This exercise shows why a laptop cannot,
and the reason is plain arithmetic.

## Two ways to write down n bits

A classical register is a group of bits that holds one value. A register of `n`
bits takes `n` bits to write down. Fifty bits fit in seven bytes, which is almost
nothing. The register holds one value at a time, and to write it down you write
down that one value.

A quantum state of `n` qubits needs far more. It has an amplitude for every
possible outcome at once:

```
n qubits  ->  2^n amplitudes
```

One qubit has two outcomes, two qubits have four, and three have eight. Each
amplitude is a complex number. Qiskit stores each one as `complex128`: two 64-bit
floats, one for the real part and one for the imaginary part. That makes 16 bytes
per amplitude.

```
classical:  n bits          ->  n / 8 bytes
quantum:    2^n amplitudes  ->  2^n * 16 bytes
```

At fifty, that is seven bytes against sixteen pebibytes. A pebibyte is 2^50
bytes, roughly a million gigabytes. And the quantum side doubles with every qubit
you add.

## Sixteen bytes makes the table tidy

Every ten qubits, the figure stays 16 and only the unit moves up. That is because
2^10 is 1024, and 1024 is exactly one step between binary units:

| qubits | amplitudes | to simulate | classical register |
|---|---|---|---|
| 10 | 1024 | 16 KiB | 2 bytes |
| 20 | about a million | 16 MiB | 3 bytes |
| 30 | about a billion | 16 GiB | 4 bytes |
| 40 | about a trillion | 16 TiB | 5 bytes |
| 50 | about a quadrillion | 16 PiB | 7 bytes |

Each qubit you add doubles the amplitudes and the memory. It adds only one bit to
the classical register.

The units in the table are binary. A kibibyte (KiB) is 1024 bytes, where a
kilobyte is 1000. `BUDGET_BYTES` in `exercise.py` uses binary units too. So the
two never disagree the way GB and GiB do, by about 7 percent.

## The sentence people get wrong

It is tempting to say that a quantum computer "stores 2^n numbers at once", and
that its advantage comes from there. That sentence is wrong, and the difference
matters.

The exponential cost above is the cost of writing the state down on a classical
machine, one amplitude at a time. A quantum computer does not write the
amplitudes down. It is in that state. When you measure it, you get one outcome,
and never 2^n numbers. You cannot read the amplitudes out like stored data.

The arithmetic proves something narrower. Past a few dozen qubits, nobody can
check your answer by writing the whole statevector down. Methods that never write
it down reach further, as the last section explains. That is a real and important
fact. It is a different claim from "a quantum computer is exponentially faster".
That question is separate and much harder, and the field has not finished
answering it.

## What it changes for you

Until now, you could always check your work against a simulator that knew
everything. Exercise 07 printed the whole statevector. Exercise 08 printed the
whole matrix.

Past a few dozen qubits, that safety net is gone, and nothing general replaces
it. The rest of Act III gets you ready for that:

- Exercise 13 brings old code up to date with current Qiskit.
- Exercise 14 runs a circuit on a real device.
- Exercise 15 reads a noisy result honestly.
- Exercise 16 corrects what can be corrected.

## Your task

Fill in three functions in `exercise.py`:

| Name | What it returns |
|---|---|
| `amplitudes_for(n)` | how many amplitudes a statevector of `n` qubits has |
| `quantum_bytes_for(n)` | how many bytes those amplitudes take up |
| `classical_bytes_for(n)` | how many bytes an `n`-bit classical register needs |

Each one must return a whole number, of type `int`.

Take care with the last one. A byte holds eight bits. A register of nine bits
needs two whole bytes, never one and an eighth. So the answer rounds up.

The runner checks the two quantum functions against statevectors it really
builds, up to 20 qubits. It checks `quantum_bytes_for` at 30, 40, 50 and 100
qubits by arithmetic alone. Nothing here allocates gigabytes, on your machine or
on the automated test servers.

It also times how long statevectors of 14 to 22 qubits take to build, so you can
watch the cost grow. The timings vary from run to run, and nothing passes or
fails on them.

## Run it

```bash
qx run 12
```

## What you should take away

When someone tells you they simulated a quantum algorithm, ask first how many
qubits it used. Under about 30 qubits, it runs on a laptop. Above about 50, no
computer holds the whole state. Then either the claim needs another look, or they
used a method that never stores the whole state. Tensor networks and related
methods do reach further. They exploit the structure of one particular circuit
and skip writing down every amplitude. That makes their claim narrower than it
first sounds.
