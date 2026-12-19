# 16 - Correcting what readout got wrong

Exercise 15 taught you to measure how far a noisy result is from the ideal one.
It also taught you to stop treating that distance as a bug in your circuit. That
was the honest half of the job. This exercise is the other half.

You can take back some of that distance. The cheapest part needs no new physics
at all. It needs a 4 by 4 matrix and the linear algebra you already know.

## Where the error is

Not every error happens while the circuit runs. A large share happens at the
very end, in the measurement, which takes only a few microseconds. In that step
the device decides whether the qubit it probed was a 0 or a 1. Sometimes it
decides wrong.

This failure has a useful property: to a good approximation, it does not depend
on what your circuit did. It corrupts the reading and leaves the state alone. So
you can measure it once, on its own, and then remove it from anything you run
afterwards.

## Measuring the lie

Prepare a state whose answer you already know, measure it, and write down what
comes back.

If you prepare `00`, an honest device would report `00` every single time. A
real device reports `00` about 95% of the time, and something else the rest of
the time. Do this for all four two-qubit states and you get sixteen numbers,
like these:

```
                prepared
              00    01    10    11
        00  0.95  0.04  0.02  0.00
measured 01  0.03  0.94  0.00  0.02
        10  0.02  0.00  0.95  0.04
        11  0.00  0.02  0.03  0.94
```

Read down a column. Each column shows what the device reports for one prepared
state. It is a probability distribution, so each column adds up to 1.

Call this matrix `A`. It describes what this device does to a distribution on
the way out.

The numbers above are an example. The runner measures its own matrix on a
simulated device. That device is `FakeManilaV2`, a saved snapshot of a
five-qubit IBM device, noise included. Its numbers come out close to these.

Strictly, `A` catches a little more than readout error. To prepare `01`, the
circuit applies an `x` gate, and that gate is noisy too. So a little of its
error lands in the same column as the readout error. On this device, the readout
error is more than fifty times the error of the `x` gate. That is why the matrix
is named after readout.

The careful name for `A` is the assignment matrix. The entries off its diagonal
are assignment errors: the chance that a state prepared as one thing is reported
as another. Their cause is called SPAM, short for state preparation and
measurement. SPAM is the wider category, and it also covers the preparing gate.
So assignment error is the quantity you measure, and SPAM is what makes it
nonzero.

## Undoing it

Say `true` is the distribution your circuit really produced, and `observed` is
what the device reported. Then

```
observed = A @ true
```

In Python, `@` means matrix multiplication. This equation is the matrix saying,
for each prepared state, where its shots ended up. A matrix equation that you
can read forwards, you can also solve backwards:

```
true = A^-1 @ observed
```

Here `A^-1` is the inverse of `A`: the matrix that undoes what `A` does. One
inversion gives you an estimate of the distribution you would have seen on a
device with perfect readout.

## Two honest warnings

The first warning: the correction can return counts that are impossible. You
apply the inverse of a noisy matrix to noisy data. Nothing guarantees that the
result is a valid probability distribution. You will see this in the run that
this exercise gives you. Two outcomes come back slightly negative, and the
agreement lands a little past 1.0. A real device can produce neither.

Your code is not at fault. The method is extrapolating further than 4096 shots
can support. A seed is a number that fixes the random choices of a simulator.
This exercise uses fixed seeds, chosen so that you see the problem on every run.
The problem is common, though. With other seeds, at least one negative count
turns up in about two runs out of five.

Tools built for real use can add one more step: they replace the result with
the nearest valid probability distribution. Qiskit offers this step as
`QuasiDistribution.nearest_probability_distribution`. It trades a little bias
for an answer that is always physical. The raw inverse is still the version to
meet first, because you can see every step of it, including this one.

The second warning: the correction only fixes what the matrix saw. `A` was built
from four circuits that do almost nothing. So it holds readout error, plus the
little that the preparing `x` gates add, and nothing else. The gates of the
circuit you care about ran before any of this, and their errors stay.

On this device, those gate errors cost the Bell circuit about half a percent of
agreement. Averaged over many runs, the corrected agreement lands about that far
below 1.0. That gap is the damage done while the circuit was running. In the
fixed run here, shot noise hides the gap and pushes the result slightly past
1.0. Shot noise is the randomness that comes from taking a finite number of
shots.

## Your task

`prepare` is given. It applies the little-endian bit order from exercise 11, and
it does nothing else. The label `"01"` means that qubit 0 was measured as 1, so
qubit 0 is the one that gets the `x`.

The runner does all the sampling and hands you the counts. So both of your
functions are pure: their result depends only on their arguments. That means you
can test them by hand.

| Function | What it does |
|---|---|
| `response_matrix(columns)` | the 4 by 4 matrix above, from one counts dict per prepared state |
| `corrected(matrix, counts)` | the counts you would have seen with perfect readout |

`columns` is a dict that maps each prepared label to the counts that came back.
`response_matrix` returns a 4 by 4 NumPy array. `corrected` returns a dict that
maps each label to a number.

## Run it

```bash
qx run 16
```

## What you should take away

Error mitigation is the name for techniques that reduce the effect of noise on
your results. It is a whole family, and this exercise shows its cheapest member.

IBM offers several more in IBM Quantum Compute, its cloud service for running
circuits on IBM hardware. That service was formerly called Qiskit Runtime. Its
techniques work in the same spirit: measure how the device deviates, then
correct for it.

- Twirled readout error extinction (TREX) is a refined version of the method in
  this exercise. Random bit flips around each measurement make the readout error
  simple to undo. The IBM Estimator applies it by default, and the IBM documentation calls
  its cost minimal.
- Zero-noise extrapolation (ZNE) runs your circuit at several noise levels on
  purpose, then extrapolates back to zero noise.

None of them make the machine perfect. All of them win back some of the distance
you learned to measure in exercise 15.
