"""Exercise 04 - measurement, or the result is empty.

Fill in the TODOs, then run:  qx run 4
"""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

SHOTS = 2048

qc = QuantumCircuit(1)
qc.h(0)

# TODO: add a measurement. One method call measures every qubit and adds the classical bits.


# The seed makes the counts the same on every run.
sampler = StatevectorSampler(seed=1234)

# TODO: run the circuit for SHOTS shots and assign the finished result.
#       run() takes a list of circuits, and it returns a job rather than the result.
result = None
