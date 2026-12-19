## Hint 1

The shape of the loop matters more than the arithmetic. Each prepared state
fills one column of the matrix.

Write the outer loop over the prepared label and the inner loop over the
measured label. Then the indices land the right way round: in `matrix[i][j]`,
`j` is the prepared label and `i` is the measured one.

Use `counts.get(measured, 0)` instead of `counts[measured]`. An outcome that
never occurred is missing from the dict, and indexing a missing key raises
`KeyError`.

## Hint 2

```python
def response_matrix(columns):
    matrix = np.zeros((4, 4))
    for j, prepared in enumerate(LABELS):
        counts = columns[prepared]
        total = sum(counts.values())
        for i, measured in enumerate(LABELS):
            matrix[i, j] = counts.get(measured, 0) / total
    return matrix
```

Check two things before you move on:

- `matrix.sum(axis=0)` adds up each column, so it should give four ones.
- The four biggest numbers in the matrix should sit on its diagonal.

If your rows sum to 1 instead of your columns, you have built the transpose: the
same matrix, flipped over its diagonal. The runner tells you so, and it does not
let that matrix through.

For `corrected`, the equation to undo is `observed = A @ true`. You have `A` and
you have `observed`, so you are solving for `true`.

## Hint 3

```python
def corrected(matrix, counts):
    observed = np.array([counts.get(label, 0) for label in LABELS], dtype=float)
    true = np.linalg.solve(matrix, observed)
    return {label: float(value) for label, value in zip(LABELS, true, strict=True)}
```

`np.linalg.solve(A, b)` solves `A @ x = b` for `x`. You could also write
`np.linalg.inv(matrix) @ observed` and get the same answer. Solving is one step
instead of two, and it is better behaved numerically. That matters more as the
matrix gets closer to singular, which means closer to having no inverse.

This repository checks its code with Ruff, a linter: a tool that flags likely
mistakes. Ruff asks every `zip` call for an explicit `strict=` argument. With
`strict=True`, `zip` raises a `ValueError` if the two sides ever differ in
length. Without it, `zip` silently stops at the end of the shorter one.

Do not clamp the negative values to zero. The last panel that the runner prints
exists to show you what the raw method really produces. Clamping also breaks the
shot total, which the runner checks. Each column of the matrix sums to 1, and
that is exactly what keeps the total the same through the solve.
