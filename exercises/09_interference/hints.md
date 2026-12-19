## Hint 1

For `qc_undo`, you already know the gate. Apply it twice, both times on qubit 0.

For `qc_flip`, keep those two gates and put one more gate between them.
Exercise 07 listed the single-qubit gates that change only the `|1>` amplitude.
You want the one that multiplies it by -1.

For `coin_model_prediction`, read the question twice. It asks what the wrong
model predicts. It does not ask what you will measure.

## Hint 2

```python
qc_undo.h(0)
qc_undo.h(0)
```

That is all `qc_undo` needs. Once the whole exercise passes, the runner shows all
512 shots coming back as 0.

For `qc_flip`, the middle gate is `z`.

For the prediction: if a gate randomises a bit, a second use cannot un-randomise
it. So the coin model says 0.5, however many times you apply the gate. The
experiment destroys exactly that prediction.

## Hint 3

```python
qc_undo = QuantumCircuit(1)
qc_undo.h(0)
qc_undo.h(0)

qc_flip = QuantumCircuit(1)
qc_flip.h(0)
qc_flip.z(0)
qc_flip.h(0)

coin_model_prediction = 0.5
```

Worth trying afterwards: replace `z` with `s`. The `s` gate multiplies the `|1>`
amplitude by i instead of -1, which is half the phase turn of `z`. You land
exactly halfway between the two behaviours, back at 50/50, and this time the
outcome really is random. The check fails while `s` is there, because the circuit
is no longer a NOT.
