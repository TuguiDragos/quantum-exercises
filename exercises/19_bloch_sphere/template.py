"""Exercise 19 - the picture behind the numbers.

Fill in the TODOs, then run:  qx run 19
"""

import math

from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp

# Given: the answers to exercises 17 and 18.
observable_z = SparsePauliOp("Z")
observable_x = SparsePauliOp("X")


def expectation(circuit, observable):
    """The expectation value of `observable` on `circuit`, as a float."""
    result = StatevectorEstimator().run([(circuit, observable)]).result()
    return float(result[0].data.evs)


# TODO: the Y observable on a single qubit, the same way the other two are built.
observable_y = None


# TODO: return the three Bloch coordinates of `circuit` as (x, y, z), where
#       x is <X>, y is <Y> and z is <Z>. Call `expectation` once per axis.
#       Do not add a measurement to the circuit.
def bloch_vector(circuit):
    return None


# TODO: return the two angles that locate the point, as (theta, phi), in radians.
#       theta = arccos(z / length), measured down from +Z, so |0> is 0 and |1> is pi.
#       phi = atan2(y, x), measured around the equator from +X, so |+> is 0.
#       math.atan2 takes y FIRST. Its range of -pi to pi needs no shifting.
def angles(vector):
    return None
