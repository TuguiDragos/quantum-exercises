## Hint 1

`observable_y` is built exactly like the two observables given above it. One
letter changes.

For `bloch_vector`, you already have everything you need: `expectation` is in
the file, and so are the observables for X and Z. Call `expectation` three times
on the same circuit, once per axis. Return the answers in the order `(x, y, z)`.

Check yourself before you move on. An empty one-qubit circuit is the state
`|0>`, and it should come back as `(0, 0, 1)`. If your z is not 1, you are not
computing `<Z>`.

## Hint 2

```python
observable_y = SparsePauliOp("Y")


def bloch_vector(circuit):
    return (
        expectation(circuit, observable_x),
        expectation(circuit, observable_y),
        expectation(circuit, observable_z),
    )
```

For `angles`, work out the two halves separately.

`theta` comes from the height. Unpack the triple, get the length with
Pythagoras in three dimensions, and take `math.acos` of `z / length`. Do not
assume that the length is 1. The runner also tests a point inside the sphere,
with length 0.5. There, `math.acos(z)` without the division gives the wrong
angle.

`phi` comes from the shadow that the point casts on the equator, which is the
`(x, y)` pair. The angle of a two-dimensional vector is `math.atan2`, and it
wants `y` before `x`.

## Hint 3

```python
def angles(vector):
    x, y, z = vector
    length = math.sqrt(x * x + y * y + z * z)
    theta = math.acos(max(-1.0, min(1.0, z / length)))
    phi = math.atan2(y, x)
    return theta, phi
```

Three things are worth knowing about this code.

First, write `math.atan2(y, x)`, not `atan2(x, y)`. Swapping the arguments
measures the angle from the Y axis instead of from X. Then `|+>` comes back as
`pi/2` instead of `0`. The two orders agree only where `x` and `y` are equal.

Second, do not use `atan(y / x)`. It cannot tell `|+>` from `|->`, because both
have `y / x` equal to zero. It also divides by zero on the Y axis. `atan2` keeps
the two signs apart and handles the axes.

Third, the clamp in `acos` is a safety net. At the poles, the Estimator returns
exactly 1 and -1. You also divide `z` by a length computed from the same three
numbers. So the ratio stays between -1 and 1 for the vectors in this exercise,
even with rounding. But `math.acos` raises `ValueError` for any number outside
that range, however small the excess. It does not return a slightly wrong
angle. The clamp guards against that, in case a ratio ever lands a hair past 1.
