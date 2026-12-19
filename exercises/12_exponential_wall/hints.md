## Hint 1

Count the outcomes by hand for the first few sizes, and the pattern appears.

One qubit can be measured as `0` or `1`, so it has two amplitudes. Two qubits
give `00`, `01`, `10` and `11`, so four. Three qubits give eight. Each new qubit
doubles what was already there. Python writes powers with `**`.

`quantum_bytes_for` calls `amplitudes_for` and multiplies by
`BYTES_PER_AMPLITUDE`. The file already defines that constant for you.

`classical_bytes_for` is the odd one out, on purpose. It has no `2**n` anywhere
in it. A classical register holds one value, so `n` bits cost `n` bits. To turn
bits into bytes, divide by eight.

## Hint 2

```python
def amplitudes_for(n):
    return 2**n


def quantum_bytes_for(n):
    return amplitudes_for(n) * BYTES_PER_AMPLITUDE
```

For the last one, work out `classical_bytes_for(9)` in your head before you write
any code. Nine bits do not fit in one byte. They need two, and the second byte is
mostly empty. Any answer that gives 1 has rounded the wrong way, and `9 // 8`
gives exactly that.

Check the edges too: 8 bits is 1 byte, 9 bits is 2, 16 bits is 2, and 17 bits
is 3.

## Hint 3

```python
def classical_bytes_for(n):
    return math.ceil(n / BITS_PER_BYTE)
```

`math` is already imported at the top of the file, so you have nothing to add.
`math.ceil` rounds up, and "how many whole bytes do I need" always means rounding
up.

To skip the import, use `-(-n // BITS_PER_BYTE)`, which gives the same result.
The `//` operator divides and rounds down. Negating before and after turns that
into rounding up.

Do not use `round`. It rounds to the nearest whole number, so nine bits would come
back as one byte. Most of the cases the checker tries would then fail.

Once all three functions pass, read the ratio column in the first result panel.
That number explains why this exercise sits where it does in the course.
