## Hint 1

`joint_observable` needs two calls to `observable_at`, one per angle, combined
with `tensor`.

The only thing to get right is which one goes where. Alice has qubit 0, and
`tensor` puts its argument on the lower-numbered qubit. So the observable of
Alice is the one inside the parentheses.

`correlation` is the Estimator call from exercise 17, with `bell()` as the
circuit and your joint observable as the observable.

## Hint 2

```python
def joint_observable(alice_angle, bob_angle):
    return observable_at(bob_angle).tensor(observable_at(alice_angle))
```

For `correlation`, build that observable, run it through the Estimator, read
`.data.evs`, and wrap the value in `float`.

Before you write `chsh`, check one number by hand. `correlation(0, 0)` should be
1. Both sides use the same angle, and at equal angles the two qubits of this
Bell state always agree. Rounding may show it as `0.9999999999999998`. If you
get 1 for every pair of angles, the observable is probably not reaching the
Estimator.

## Hint 3

```python
def joint_observable(alice_angle, bob_angle):
    return observable_at(bob_angle).tensor(observable_at(alice_angle))


def correlation(alice_angle, bob_angle):
    observable = joint_observable(alice_angle, bob_angle)
    result = StatevectorEstimator().run([(bell(), observable)]).result()
    return float(result[0].data.evs)


def chsh(a0, a1, b0, b1):
    return correlation(a0, b0) + correlation(a0, b1) + correlation(a1, b0) - correlation(a1, b1)
```

The sum has three plus signs and one minus sign. The minus goes on the pair
where both people used their second angle. At these angles, three of the four
correlations are `+cos(pi/4)` and the fourth is `-cos(pi/4)`. Put the minus on
any of the other three terms, and the terms cancel in pairs, so S comes out as
0. Leave the minus out altogether, and you get `sqrt(2)`. No sign mistake can
give 2 here. So if you land on 2, something other than the signs is wrong.
