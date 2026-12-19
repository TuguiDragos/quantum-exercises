## Hint 1

`THETA` is `pi/3`, so the half angle `THETA / 2` is `pi/6`. That is 30 degrees.

You need the cosine and the sine of 30 degrees. Then you need to do one more thing to
each of them.

If you compute them in Python, remember that `math.cos` and `math.sin` take radians.
`THETA` is already in radians.

## Hint 2

The Born rule says that a probability is the squared magnitude of an amplitude.

```
amplitude of "0" = cos(pi/6) = 0.8660...
amplitude of "1" = sin(pi/6) = 0.5
```

Those are not your answers yet. Square each one.

A good sanity check before you run: your two probabilities must add up to exactly 1.
The two amplitudes above add up to 1.366. That is how you can tell at a glance that
they are not probabilities.

## Hint 3

```python
predicted = {
    "0": math.cos(THETA / 2) ** 2,
    "1": math.sin(THETA / 2) ** 2,
}
```

That gives 0.75 and 0.25. Writing the literals `0.75` and `0.25` also passes. The
expression has one advantage: it stays correct for any angle. You can reuse it to try
other angles in your own code. The runner itself only accepts the given circuit, so
changing `THETA` in `exercise.py` makes the check fail.
