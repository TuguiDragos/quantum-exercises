## Hint 1

`build_bell` is the circuit from exercise 11, plus one line at the end that adds
the measurement.

`to_isa` needs two lines: build a pass manager, then run the circuit through it.
`generate_preset_pass_manager` is already imported for you.

## Hint 2

The pass manager that `generate_preset_pass_manager` builds is a transpiler set
up for one specific backend. You build it, then you use it:

```python
pass_manager = generate_preset_pass_manager(optimization_level=1, backend=backend)
result = pass_manager.run(circuit)
```

`optimization_level` goes from 0 to 3. Higher levels can find a shorter circuit,
but they take longer. Level 1 means light optimization, which is plenty for two
gates. If you leave the argument out, Qiskit uses level 2.

Remember to `return` what `.run()` gives back. Returning the original `circuit`
is the mistake this exercise is built around.

## Hint 3

```python
def build_bell() -> QuantumCircuit:
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()
    return qc


def to_isa(circuit: QuantumCircuit, backend) -> QuantumCircuit:
    pass_manager = generate_preset_pass_manager(optimization_level=1, backend=backend)
    return pass_manager.run(circuit)
```

When the exercise passes, the result panel lists the gates of your circuit before
and after transpiling. Your Hadamard usually becomes `rz` and `sx`.
