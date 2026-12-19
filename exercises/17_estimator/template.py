"""Exercise 17 - the Estimator, and what it returns.

Fill in the TODOs, then run:  qx run 17
"""

from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp

# TODO: the Z observable on a single qubit.
#       SparsePauliOp takes the Pauli as a string.
observable_z = None


# TODO: return the expectation value of `observable` on `circuit`, as a float.
#       Run one (circuit, observable) pair through StatevectorEstimator and read
#       result[0].data.evs. Do not add a measurement to the circuit.
def expectation(circuit, observable):
    pass


# TODO: the same number, from counts instead of from the Estimator: P(0) - P(1).
#       The counts dict has one-character keys here.
def z_from_counts(counts):
    pass
