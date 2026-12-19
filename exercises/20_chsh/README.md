# 20 - CHSH, the inequality that settles it

Exercise 11 left a debt. You built the Bell state and saw the two qubits agree
on every shot. Its README then told you plainly that this proves nothing. Flip
one coin, seal the result in two envelopes, and hand one envelope to each
person. The two envelopes agree every time, and nothing quantum happened.

A shared coin reproduces everything you measured there. This exercise is where
that stops being true.

## The idea

Two people, Alice and Bob, each hold one qubit from the same Bell pair. Each of
them picks one of two measurement angles and writes down the answer, `+1` or
`-1`.

Repeat this many times. Then, for any pair of angles, you can compute the
average of the answer of Alice times the answer of Bob:

```
E(a, b) = <A(a) x B(b)>
```

Here `A(a)` is what Alice measures at angle `a`, and `B(b)` is what Bob
measures at angle `b`. The `x` stands for the tensor product: the two
observables act together, one on each qubit.

Now combine four of those averages, with two angles for each person:

```
S = E(a0, b0) + E(a0, b1) + E(a1, b0) - E(a1, b1)
```

This combination is chosen for one reason. Suppose the answers were decided in
advance. Then `A0`, `A1`, `B0` and `B1` are plain numbers, each `+1` or `-1`,
sitting in envelopes before anyone measures. Factor the expression:

```
S = A0(B0 + B1) + A1(B0 - B1)
```

`B0` and `B1` are each `+1` or `-1`. So one of the two brackets is always `0`,
and the other is always `+2` or `-2`. Whatever is in the envelopes,

```
|S| <= 2
```

An average over many runs cannot get past that limit either. There are only
sixteen ways to fill four envelopes. The runner tries all sixteen and shows you
the best that any of them manages.

## What quantum mechanics does

For the Bell state, `E(a, b)` works out to `cos(a - b)`. Take these angles:

```
a0 = 0        a1 = pi/2
b0 = pi/4     b1 = -pi/4
```

Then three of the four terms are `+cos(pi/4)`. The fourth term is
`-cos(pi/4)`, and S subtracts it. So all four terms add up instead of
cancelling:

```
S = 4 * cos(pi/4) = 2 * sqrt(2) = 2.828...
```

That is past 2 by about 41%, far more than any rounding error. No set of
envelopes can do that, so the answers were not sitting in envelopes. No quantum
state can go further either: `2 * sqrt(2)` is the largest value that quantum
mechanics allows, a limit called the Tsirelson bound.

This is the theorem of John Bell, in a form that a lab can test. John Clauser,
Michael Horne, Abner Shimony and Richard Holt gave it this form in 1969. Their
initials give it the name CHSH. Labs have tested it many times since, with
fewer and fewer loopholes. The 2022 Nobel Prize in Physics went to Alain Aspect,
John Clauser and Anton Zeilinger for experiments like these.

## What you compute here, exactly

This exercise is about precision, so here is exactly what it computes.
`correlation` asks `StatevectorEstimator` for an expectation value. The
Estimator works that value out from the state vector, without sampling. There
are no shots and no error bars, and `S` comes back as `2.828427...` on every
run.

So what you produce is the quantum prediction, calculated exactly. A real Bell
test measures instead. It repeats each of the four angle pairs many times. It
ends up with a number that carries a statistical uncertainty. Then it has to
close the loopholes that would let the envelopes back in. Two of them are:

- detectors that miss too many events;
- two sides close enough that a signal could travel between them in time.

The first experiments to close both loopholes at once came in 2015. Three groups
did it, within months of each other.

Another loophole is separate: some earlier influence might have shaped the
measurement settings themselves. The 2015 experiments did not close it. Later
experiments narrowed it. They chose the settings from the light of distant
stars, and then from the light of quasars. Quasars are very bright, very distant
galaxy cores. In both cases, the light left its source long before the equipment
existed.

What this exercise settles is the arithmetic. The prediction is past 2, and no
assignment of answers in advance can reach it. The laboratories showed that the
world agrees with the prediction. That experimental work is what earned Aspect,
Clauser and Zeilinger the Nobel Prize.

## Building the observable

Alice measures qubit 0 and Bob measures qubit 1. So you need a two-qubit
observable that applies one single-qubit observable to each qubit.

`tensor` puts its argument on the lower-numbered qubit:

```python
bob_observable.tensor(alice_observable)
```

This is the same little-endian rule as for the counts strings in exercise 11:
the one written on the right is qubit 0.

## Your task

`observable_at` and the Bell circuit `bell()` are given. They are the answers to
exercise 18 and exercise 11.

1. `joint_observable(alice_angle, bob_angle)`: the two-qubit observable, with
   Alice on qubit 0.
2. `correlation(alice_angle, bob_angle)`: its expectation value on the Bell
   state.
3. `chsh(a0, a1, b0, b1)`: the four-term combination above.

## Run it

```bash
qx run 20
```
