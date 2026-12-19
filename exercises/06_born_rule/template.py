"""Exercise 06 - the Born rule, on paper first.

Fill in the TODOs, then run:  qx run 6
"""

import math

from qiskit import QuantumCircuit

THETA = math.pi / 3

# Given. Leave this circuit as it is: the runner checks that it has not changed.
qc = QuantumCircuit(1)
qc.ry(THETA, 0)
qc.measure_all()

# TODO: fill in the probability of each outcome, worked out on paper.
#       The amplitudes: Ry(theta)|0> = cos(theta/2)|0> + sin(theta/2)|1>
#       math.cos and math.sin take radians, which is what THETA already is.
predicted = {
    "0": None,
    "1": None,
}
