"""Exercise 16 - correcting what readout got wrong.

Fill in the TODOs, then run:  qx run 16
"""

import numpy as np
from qiskit import QuantumCircuit

# The four two-qubit outcomes, in the order the matrix rows and columns use.
LABELS = ("00", "01", "10", "11")


def prepare(label):
    """Return a measured circuit that prepares the basis state `label`.

    Given to you. As in exercise 11, the RIGHT character of the label sets qubit 0.
    """
    qc = QuantumCircuit(2)
    if label[1] == "1":
        qc.x(0)
    if label[0] == "1":
        qc.x(1)
    qc.measure_all()
    return qc


# TODO: build the response matrix from `columns`, a dict: prepared label -> counts.
#       Entry [i][j] is the probability of MEASURING LABELS[i] when LABELS[j] was
#       prepared, so column j is the counts for LABELS[j] divided by its own total.
#       Return a 4x4 numpy array whose columns each add up to 1.
def response_matrix(columns):
    return None


# TODO: undo the readout error. Put `counts` into a vector in LABELS order,
#       solve A @ true = observed with np.linalg.solve(matrix, vector), and
#       return a dict label -> number. Do not clamp negatives to zero: that
#       breaks the shot total the runner checks.
def corrected(matrix, counts):
    return None
