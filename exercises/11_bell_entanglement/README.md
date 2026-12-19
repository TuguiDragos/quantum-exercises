# 11 - Bell state, and which bit is which

Two gates give you one of the most famous states in quantum computing:

```
(|00> + |11>) / sqrt(2)
```

It is called a Bell state. Measure it and you get `00` about half the time and
`11` about half the time. In the ideal case, `01` and `10` never appear, on any
shot.

Be careful about what that proves, because people often misquote it.

Perfect agreement on its own is not mysterious. Flip one coin, seal the answer in
two envelopes, hand one to each person: they agree every time, and nothing
quantum happened. Everything you measure in this exercise can be reproduced that
way. Nothing here rules out the two qubits having agreed in advance.

No pair of envelopes can reproduce the pattern that appears when you measure the
two qubits along different axes. The physicist John Bell proved this in 1964,
which is why the state carries his name. Exercise 20 is where you work it out.

## The endianness trap

Endianness is the order in which you number the bits of a string. Qiskit uses
little-endian order. In a counts key like `"01"`:

```
  "01"
   ||
   |+--- qubit 0   (rightmost)
   +---- qubit 1
```

The rightmost character is qubit 0. Many textbooks write it the other way round,
so people often think their gates landed on the wrong qubit.

Here is a concrete case. Apply `x` to qubit 0 of a fresh two-qubit circuit and
measure. The counts key you get back is `"01"`, and never `"10"`.

## Your task

1. Build `qc`, a circuit that prepares `(|00> + |11>) / sqrt(2)`. Two gates are
   enough.
2. Set `label_q0_only` to the counts bitstring that means "qubit 0 measured 1,
   qubit 1 measured 0".
3. Set `impossible_outcomes` to the Python set of bitstrings that an ideal Bell
   state can never produce.

Do not add measurements to `qc`. The runner needs the statevector first, and it
adds the measurements itself before it samples.

## Run it

```bash
qx run 11
```

## Looking ahead

Point 3 holds for a perfect simulator. In exercise 14, `01` and `10` show up
anyway, at a few percent. That happens on real hardware and on its noise-modelled
simulator. They come from noise, so your circuit is fine and so is the physics.
Exercise 15 is about reading them honestly.
