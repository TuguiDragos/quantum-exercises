# 19 - The picture behind the numbers

Exercise 17 gave you one expectation value. Exercise 18 showed you how to get
one along an axis the hardware cannot read directly. This exercise takes three
of them and turns a single qubit into a point you can look at.

## Three numbers are enough

A one-qubit state has two complex amplitudes, which makes four real numbers.
Normalisation removes one of them, because the probabilities must add up to 1.
Global phase removes another, because multiplying the whole state by a phase
changes nothing you can measure. So only two degrees of freedom survive: two
numbers that you can change independently. Two degrees of freedom make a
surface, and here that surface is a sphere, called the Bloch sphere.

The three coordinates of the point are three expectation values that you
already know how to compute:

```
x = <X>        y = <Y>        z = <Z>
```

The arrow from the center of the sphere to the point is called the Bloch vector.

That is the whole construction. There is no new machinery. You call the same
primitive three times, with a different Pauli each time.

## Where the familiar states land

| state | x | y | z | where |
|---|---|---|---|---|
| `\|0>` | 0 | 0 | +1 | north pole |
| `\|1>` | 0 | 0 | -1 | south pole |
| `\|+>` | +1 | 0 | 0 | equator, front |
| `\|->` | -1 | 0 | 0 | equator, back |
| `\|+i>` | 0 | +1 | 0 | equator, right |
| `\|-i>` | 0 | -1 | 0 | equator, left |

Here `|+i>` is `(|0> + i|1>) / sqrt(2)`, and `|-i>` is `(|0> - i|1>) / sqrt(2)`.
The words front, back, right and left picture the sphere with +X pointing at
you and +Y pointing to your right.

Look at the poles. `|0>` and `|1>` are the two outcomes your device can report,
and they sit at opposite ends of the sphere. Every other state sits somewhere in
between. Geometrically, that "in between" is exactly what superposition means.

## Why the length is always 1

For any state that a one-qubit circuit prepares without measurement,

```
x^2 + y^2 + z^2 = 1
```

So the point is always on the surface, never inside it. Points strictly inside
the sphere do exist. They describe mixed states, which are random mixtures of
states. You get one when the qubit is entangled with something else, or when
noise has damaged it. This exercise stays on the surface.

## Global phase, finally visible

Exercise 07 told you that global phase has no physical meaning. It also told
you that this is why the runner compares states with `equiv` instead of `==`.
You had to take that on trust, because every amplitude really did change.

Here you can see it. Multiply the whole state by `i`, and all three expectation
values come back identical, because the point did not move. Global phase is one
of the two numbers that the sphere leaves out. Coordinates that do not record it
cannot be confused by it.

## The half angle, resolved

Exercise 06 made a point of `Ry(theta)` producing `cos(theta/2)` and
`sin(theta/2)`, and warned you that the half was easy to miss. On the sphere,
the same gate turns the point by exactly `theta`, with no half in sight.

Both statements are true, and neither one causes the other. The half is already
in the amplitudes, before any sphere is drawn. `Ry(theta)` is
`exp(-i * theta * Y / 2)`, and the 2 in that exponent is where the half comes
from. The sphere neither adds it nor removes it.

Now set `theta = 2 * pi` and look carefully at what differs. The Bloch vector is
back where it started, and so is the state. The density matrix is the same: that
is another way to write a state, and it leaves out global phase. X, Y and Z are
the same too, and nothing you can measure on this qubit tells the two apart.
What changed is the statevector that Qiskit gives you, which now reads `-|0>`.
At `4 * pi`, even that comes back.

So be careful what you conclude from it. The previous section already showed
that a global sign cannot be observed, and this is the same sign. On a single
qubit, the factor of two is bookkeeping. The sphere is right to draw both states
at the same point.

It stops being bookkeeping as soon as only part of a system turns. Rotate one
branch of a superposition by `2 * pi`, and leave the other branch alone. The
sign that was global to that branch is now relative between the two branches. A
relative sign can be measured: it is exactly what takes `|+>` to `|->`. So a
full turn does change something, but you only see the change next to a part
that did not turn.

## Your task

`expectation` is given. It is the answer to exercise 17, so you do not write it
twice.

| Name | What it is |
|---|---|
| `observable_y` | the Y observable on one qubit |
| `bloch_vector(circuit)` | the three coordinates, as `(x, y, z)` |
| `angles(vector)` | the pair `(theta, phi)` that locates the point, in radians |

`theta` is measured down from the north pole, so `|0>` is 0 and the equator is
`pi/2`. It is `arccos(z / length)`, where `length` is the length of the vector.

`phi` is measured around the equator, starting from +X, so `|+>` is 0 and `|+i>`
is `pi/2`. It is `atan2(y, x)`. Watch the order: `math.atan2` takes `y` first.
That order looks backwards, and swapping it is an easy mistake.

Together, the two angles place the point exactly. That is the claim of this
exercise: a state written with four real numbers has only two that anything can
measure.

`theta` also lets you check the previous section. Build a circuit from
`ry(theta)`, with `theta` between 0 and `pi`, and pass its Bloch vector to
`angles`. You should get `theta` back, not half of it.

## Run it

```bash
qx run 19
```

When your code passes, the first panel the runner shows is the sphere itself,
drawn twice. The side view, with Z up and X to the right, shows how far down
from `|0>` the point sits. The view from above, with Y up and X to the right,
shows which way around the equator it went. The `*` in both views is placed by
your own three numbers, not by the runner.
