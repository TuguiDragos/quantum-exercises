## Hint 1

Both functions have the same shape. Add up the shots on some outcomes, then
divide by the total number of shots.

`AGREEING` and `DISAGREEING` are already defined at the top of the file. You do
not need to write out the outcome names again.

For `explanation`, ask what would have to be true for each of the three answers.
Then check each one against the numbers: 93% of the shots agreed.

## Hint 2

The one trap is missing keys. The runner tests your functions on six results,
and some of them leave outcomes out. The ideal simulator case has no `01` and no
`10` at all, and the last case has no `10`. When a key is missing,
`counts["10"]` raises `KeyError`, while `counts.get("10", 0)` returns 0.

```python
shots = sum(counts.values())
agreed = sum(counts.get(outcome, 0) for outcome in AGREEING)
return agreed / shots
```

For the question: if the circuit were missing its `cx`, agreement would be near
50%, far from 93%. And if an ideal Bell state really produced those outcomes, a
noiseless simulator would show them too. It does not.

## Hint 3

```python
def agreement_rate(counts):
    shots = sum(counts.values())
    return sum(counts.get(outcome, 0) for outcome in AGREEING) / shots


def disagreement_rate(counts):
    shots = sum(counts.values())
    return sum(counts.get(outcome, 0) for outcome in DISAGREEING) / shots


explanation = "noise"
```

`1 - agreement_rate(counts)` also works for the second function. It also makes
it obvious that the two rates add up to 1.
