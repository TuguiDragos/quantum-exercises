"""Exercise 18 - a device that only measures Z.

Fill in the TODOs, then run:  qx run 18
"""

import math

from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp

# TODO: the X observable on a single qubit.
observable_x = None


# TODO: return cos(theta) * Z + sin(theta) * X as one observable, theta in radians.
#       SparsePauliOp takes a list of Paulis and a list of coefficients:
#           SparsePauliOp(["Z", "X"], coeffs=[a, b])
def observable_at(theta):
    pass


# TODO: return a NEW circuit that measures X on qubit 0. The hardware only
#       measures Z, so rotate first (H swaps the X and Z axes), then measure.
#       Work on circuit.copy(): the runner reuses the original afterwards.
def to_x_basis(circuit):
    pass
