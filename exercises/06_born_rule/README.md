# 06 - The Born rule, on paper first

Up to now, you ran a circuit and looked at what came out. This exercise turns that
order around. You predict the numbers first, and only then does the runner sample.

Predicting first is how you find out whether you understand the state. If you can
predict the histogram, you understand it. If you can only recognise it afterwards,
you do not understand it yet.

## The rule

The state of a single qubit is described by two complex numbers, called amplitudes:

```
|psi> = a|0> + b|1>
```

The Born rule says that the probability of measuring an outcome is the squared
magnitude of its amplitude:

```
P(0) = |a|^2        P(1) = |b|^2
```

The two probabilities always add up to 1.

The squaring is the step people skip. An amplitude of 0.866 gives a 75% chance,
because 0.866 squared is about 0.75. Reading it as an 87% chance is the classic
mistake. Amplitudes are not probabilities. Unlike probabilities, they can be negative
or complex.

The circuit in `exercise.py` applies `ry(pi/3)` to a qubit that starts in state 0.
The `ry` gate rotates the state by an angle around the y axis. Starting from 0, it
produces:

```
Ry(theta)|0> = cos(theta/2)|0> + sin(theta/2)|1>
```

Watch the half angle: the formula uses theta/2. That trips people up too.

## Your task

Fill in `predicted` with the probability of each outcome. Work it out on paper.

Leave the circuit as it is. The runner checks that it is still the one you were
given.

The runner then samples the circuit 4096 times. It compares your prediction with what
came out, using a tolerance set by the sampling noise.

## About that tolerance

Sampling is random, so the runner never compares your prediction with the counts for
exact equality. With N shots, the measured share of an outcome with probability p has
a standard error of:

```
SE = sqrt(p(1-p)/N)
```

The standard error is the typical size of the random scatter around p. At 4096 shots
and p = 0.75, it is about 0.0068, which is roughly 28 counts.

Two checks run on those numbers:

1. The first looks at each outcome on its own. It accepts anything within four
   standard errors.
2. The second is a chi-square goodness-of-fit test. This standard statistical test
   compares all the counts with your prediction at once. It runs at a significance
   level of alpha = 0.001: a correct prediction would fail it by bad luck in about
   one random sample out of a thousand. With only two outcomes, it is the stricter of
   the two checks: it rejects anything past about 3.3 standard errors.

So 3.3 standard errors is the bound that decides this exercise.

The runner samples with a fixed seed, so the same answer always gets the same
verdict. A correct answer passes. The usual mistakes miss by far more than either
bound. For example, using theta instead of theta/2 swaps the two probabilities. If
you give the amplitudes instead of the probabilities, the runner spots that mistake
and names it.

## Run it

```bash
qx run 6
```
