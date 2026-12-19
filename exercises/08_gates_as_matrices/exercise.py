"""Exercise 08 - gates are matrices.

Fill in the TODOs, then run:  qx run 8
"""

from qiskit import QuantumCircuit

# TODO: add gates so that qc implements controlled-Z, diag(1, 1, 1, -1).
#       Use only h and cx: the runner rejects qc.cz(...). Three gates are enough.
qc = QuantumCircuit(2)
