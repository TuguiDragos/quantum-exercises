## Hint 1

`observable_x` has the same shape as `observable_z` in exercise 17, with a
different letter.

For `observable_at`, `SparsePauliOp` accepts two lists that line up with each
other: one of Paulis and one of coefficients. The Paulis are `Z` and `X`, in
that order. The coefficients are the two numbers in front of them in the
formula.

For `to_x_basis`, the README names the gate. The part that is easy to forget is
that you still have to measure afterwards.

## Hint 2

```python
def observable_at(theta):
    return SparsePauliOp(["Z", "X"], coeffs=[..., ...])
```

Fill in `math.cos(theta)` and `math.sin(theta)`, in the same order as the
Paulis. Check before you run: `observable_at(0)` should equal `Z`. Its `Z` term
gets 1 and its `X` term gets 0, because `cos(0)` is 1 and `sin(0)` is 0.

For `to_x_basis`, the body has three steps, in this order:

```python
rotated = circuit.copy()
# rotate
# measure
return rotated
```

Without the `copy()`, `h` and `measure_all` add to the circuit you were handed,
instead of to a copy of your own. The caller then finds its circuit changed.

## Hint 3

```python
observable_x = SparsePauliOp("X")


def observable_at(theta):
    return SparsePauliOp(["Z", "X"], coeffs=[math.cos(theta), math.sin(theta)])


def to_x_basis(circuit):
    rotated = circuit.copy()
    rotated.h(0)
    rotated.measure_all()
    return rotated
```

Notice that `to_x_basis` never mentions X. It applies a Hadamard, then makes the
one measurement that the machine offers. "Measuring X" uses the same instrument
as always, pointed at a state that you turned first.
