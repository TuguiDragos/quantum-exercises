"""Exercise 14 - a Bell state on a real machine.

Fill in the TODOs, then run:  qx run 14
"""

from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager


def build_bell() -> QuantumCircuit:
    """Return a two-qubit Bell circuit, including its measurement.

    Same gates as exercise 11, but measured: hardware returns counts, not a statevector.
    """
    qc = QuantumCircuit(2)
    # TODO: add the two gates, then the measurement.
    return qc


def to_isa(circuit: QuantumCircuit, backend) -> QuantumCircuit:
    """Rewrite `circuit` into the instruction set of `backend`.

    Build a pass manager with generate_preset_pass_manager(optimization_level=1,
    backend=backend), run the circuit through it, and return what comes back.
    """
    # TODO: replace this. A real QPU rejects the circuit as it stands.
    return circuit
