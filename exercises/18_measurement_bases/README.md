# 18 - A device that only measures Z

Here is a fact about IBM quantum hardware, and it matters: the hardware can only
measure Z.

There is one kind of measurement. It asks whether the qubit is 0 or 1. That is
the same as asking for the value of `Z`. There is no button for X.

In exercise 17, the runner also tested your `expectation` function with the `X`
observable. `StatevectorEstimator` is a simulator, so it can work out `<X>`
straight from the state vector. Real hardware cannot do that. When the IBM
Estimator measures `<X>` on real hardware, it first changes the measurement
basis for you, out of sight. This exercise is about that hidden step.

A measurement basis is the pair of states that a measurement tells apart. For
Z, they are `|0>` and `|1>`. For X, they are `|+>` and `|->`.

## Rotate the state before you measure

You cannot turn the detector, but you can turn the state in front of it.

The Hadamard gate `H` swaps the X and Z axes. So if you apply `H` and then
measure Z, you get what a measurement of X would have given:

```python
qc.h(0)  # X axis is now where Z was
qc.measure_all()  # the only measurement there is
```

Check this against something you already know. `|+>` is the state for which a
measurement of X always gives +1. Apply `H` to `|+>` and you get `|0>`, which a
Z measurement reads as `0` every time. You get the same answer, with the only
instrument the machine has.

That is the whole trick. It is why "measuring in the X basis" and "applying H,
then measuring" give the same results.

## An observable at any angle

Z and X are two directions. You can also ask about a direction between them:

```
O(theta) = cos(theta) * Z + sin(theta) * X
```

At `theta = 0` this is Z. At `theta = pi/2` it is X. In between, it is an
observable in its own right. Its expectation value on the state `ry(phi)|0>` is

```
<O(theta)> = cos(theta - phi)
```

That is what you would expect from two arrows with an angle between them. The
state points at angle `phi`, and the observable points at angle `theta`. Both
angles are measured from the Z axis toward the X axis. The result is the cosine
of the angle between the two arrows.

A `SparsePauliOp` holds a weighted sum, so it can take a list of Paulis and a
list of coefficients:

```python
SparsePauliOp(["Z", "X"], coeffs=[0.8, 0.6])
```

Exercise 20 needs this way of naming a direction. The theorem of John Bell is
about what happens when two people measure along different angles. Until now,
you had no way to write that down.

## Your task

1. `observable_x`: the `X` observable on one qubit.
2. `observable_at(theta)`: the weighted sum above.
3. `to_x_basis(circuit)`: a new circuit that measures X, using the only
   measurement the hardware has.

Leave the circuit you were handed unchanged, and build your result on a copy.
The runner uses the original circuit again after your function returns.

## Run it

```bash
qx run 18
```
