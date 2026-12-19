"""Exercise 12 - why the simulator runs out.

Fill in the TODOs, then run:  qx run 12
"""

# Imported for you: math.ceil rounds up, which classical_bytes_for needs.
import math

# Exactly 8 GiB. The result panels measure your answers against it.
BUDGET_BYTES = 8 * 1024**3

# Qiskit stores each amplitude as complex128: two floats of eight bytes each.
BYTES_PER_AMPLITUDE = 16

BITS_PER_BYTE = 8


# TODO: how many amplitudes does a statevector of n qubits have?
def amplitudes_for(n):
    return None


# TODO: how many bytes do those amplitudes occupy?
#       Use amplitudes_for and BYTES_PER_AMPLITUDE, so the two answers cannot drift apart.
def quantum_bytes_for(n):
    return None


# TODO: how many bytes does a CLASSICAL register of n bits need?
#       A classical register holds one value, so it needs one bit per bit.
#       Nine bits still need two whole bytes: round up, never down.
def classical_bytes_for(n):
    return None
