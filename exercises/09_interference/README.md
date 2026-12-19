# 09 - Interference: amplitudes that cancel

So far, a sceptic could explain away everything you have seen. A qubit in
superposition gives 0 half the time and 1 half the time. So does a coin. Nothing
you have measured yet rules out a simpler story: the qubit was a random bit all
along.

This exercise ends that argument, and its idea is the most important one in the
course.

## The experiment

Apply a Hadamard to |0>. You get a 50/50 state. Now apply a second Hadamard.

Suppose `h` really did randomise the qubit, the way a coin toss does. Randomising
something twice leaves it random, so you would still see 50/50. That is what a
coin does.

Instead you get `0` on every single shot. The second Hadamard undoes the first.

## Why

Track the amplitudes instead of the probabilities. Exercise 06 showed that you
square the size of an amplitude to get a probability. Unlike a probability, an
amplitude can be negative.

The first Hadamard gives:

```
|0>  --H-->  ( |0> + |1> ) / sqrt(2)
```

The second Hadamard acts on each part separately:

```
H|0>  =  ( |0> + |1> ) / sqrt(2)
H|1>  =  ( |0> - |1> ) / sqrt(2)
```

Add those two results and divide by sqrt(2):

```
|0> component:  (1/2) + (1/2)  =  1     amplitudes reinforce
|1> component:  (1/2) - (1/2)  =  0     amplitudes cancel
```

The chance of measuring `1` drops to exactly zero. Two routes lead to `|1>`.
They arrive with opposite signs, and they cancel each other out.

Probabilities can only add. Amplitudes can also subtract. Quantum algorithms are
built on that difference, and you use it directly in exercise 10.

## The lever

Put a `z` gate between the two Hadamards. A phase gate such as `z` changes only
the `|1>` amplitude, and `z` flips its sign. Now the cancellation lands on the
other outcome: you get `1` on every shot, and never `0`.

One phase gate, applied while nothing was decided yet, flips a certain answer
completely.

## Your task

Fill in three names in `exercise.py`:

1. `qc_undo`: two Hadamards on qubit 0, so that the circuit does nothing at all.
2. `qc_flip`: the same two Hadamards with one phase gate between them, so that
   the circuit becomes a NOT.
3. `coin_model_prediction`: suppose `h` really meant "randomise the qubit". Give
   the probability this model predicts for the outcome `0` after two Hadamards.

The runner checks both circuits. Then it runs each one for 512 shots and shows you
what comes out.

## Run it

```bash
qx run 9
```
