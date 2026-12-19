## Hint 1

Two lines are enough. The first is an `import`. The second assigns a value to
`qiskit_version`.

Do not type the version number by hand, even if you know it. Ask the package.

## Hint 2

Many Python packages store their own version in an attribute whose name starts and
ends with two underscores. You may know the pattern from `__init__` and `__main__`.

To see every name the package offers, add this line under your import in
`exercise.py`:

```python
print(dir(qiskit))
```

Then run `qx run 1`. The runner shows what your file prints, in a panel titled
"output from your program". Look through the names that start with `__`.

## Hint 3

The attribute is `__version__`:

```python
import qiskit

qiskit_version = qiskit.__version__
```
