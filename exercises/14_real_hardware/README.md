# 14 - A Bell state on a real machine

Two qubits, two gates, one measurement. This is the smallest circuit worth
putting on real hardware. A QPU, or quantum processing unit, is the quantum chip
itself. This circuit needs only a few seconds of its time. What comes back is a
correlation you can read straight off the histogram, with the noise sitting on
top of it.

Before anything is sent, the runner checks the state your circuit builds, so you
know it is the entangled one. The counts alone prove only correlation. Proving
entanglement takes more, and exercise 20 is where that difference gets settled.

## You do not need an IBM account

The runner picks the most realistic backend it can reach, in this order:

1. a real IBM QPU, if you have an account, one is available, and you agree to
   send the job
2. a local simulator with a noise model taken from a real IBM device, so the
   results still look like an experiment
3. a plain simulator with no noise

The noise model comes from `FakeManilaV2`, a saved snapshot of a five-qubit IBM
device. The plain simulator is used only if that snapshot fails to load.

Your result says which backend ran it, and `qx list` records that next to the
exercise. You can finish this exercise on a plane. To set up an account, run
`qx doctor --save-account`, then `qx doctor --online` to check that IBM accepts
it.

To force the offline path even when you do have an account:

```bash
QX_OFFLINE=1 qx run 14
```

PowerShell has no such prefix form, so set the variable first. It stays set for
the rest of that PowerShell session:

```powershell
$env:QX_OFFLINE = '1'; qx run 14
```

## The step that is not optional

A plain simulator accepts almost any circuit you give it. Hardware is stricter. A
QPU runs a small, fixed set of physical operations, and its qubits are not all
connected to each other. Your circuit has to be rewritten into that instruction
set first. This rewriting is called transpiling. The result is called an ISA
circuit, where ISA stands for Instruction Set Architecture.

IBM rejects any circuit that is not an ISA circuit, and it does not rewrite the
circuit for you. A simulator that copies a real device, like the noise-modelled
one above, refuses it too. The runner checks your circuit before anything is
sent, and names any instruction the backend cannot run.

`h` is a good example: no IBM QPU runs a Hadamard directly. Transpiling turns it
into a sequence of `rz` and `sx` rotations with the same effect. You can watch it
happen:

```bash
QX_OFFLINE=1 uv run python -c "
from quantum_exercises.backends import get_backend, to_isa
from qiskit import QuantumCircuit
b = get_backend().backend
qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1); qc.measure_all()
print('before:', dict(qc.count_ops()))
print('after :', dict(to_isa(qc, b).count_ops()))
"
```

That command works in a clone of the repository, where uv finds the project
environment. Anywhere else, such as a course folder made by `qx init`, start it
with `uv run --with quantum-exercises python` instead.

It is also written for bash or zsh. In PowerShell, set `$env:QX_OFFLINE` first,
as shown above, and leave out the `QX_OFFLINE=1` prefix. If the multi-line string
gives you trouble there, put the Python on a single line, with semicolons between
the statements.

## Your task

Write two functions in `exercise.py`:

- `build_bell()` returns a two-qubit Bell circuit, with its measurement included.
- `to_isa(circuit, backend)` rewrites a circuit into the instruction set of that
  backend, and returns the result.

For the second one, use `generate_preset_pass_manager`. It builds a transpiler
set up for one specific backend. Then call `.run()` on it, with your circuit.

## Run it

```bash
qx run 14
```

Before anything goes to a real QPU, `qx` asks IBM which QPU is least busy. That
question sends no job and costs no QPU time. `qx` shows you the answer and how
many jobs are ahead of yours, then asks whether to send it.

- If you answer no, nothing is sent and nothing is checked. To check your work on
  the simulator instead, use `QX_OFFLINE=1`.
- If you answer yes, `qx` waits up to three hours for the result, because a real
  queue can take that long. Ctrl-C stops the wait. The job itself keeps running
  at IBM.

`--timeout` sets a different limit, in seconds, so `qx run 14 --timeout 3600`
waits one hour. On a simulator the limit is 15 minutes, unless you pass
`--timeout`.

`qx` never sends a job without asking first. With no terminal to answer in, as in
a script or an editor task, it stays on a local simulator. So does `qx watch`,
which re-runs on every save. The question is also skipped when there is no
account, no network, or `QX_OFFLINE` is set.

## What you should expect to see

On real hardware or on the noise-modelled simulator, `01` and `10` show up at a
few percent. Exercise 11 said an ideal Bell state can never produce those. Both
statements are true, and exercise 15 reconciles them.
