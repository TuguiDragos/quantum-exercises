"""Exercise 10 - the Deutsch algorithm in one query.

Fill in the TODOs, then run:  qx run 10
"""

import math

from qiskit import QuantumCircuit

# Given: all four functions as phase oracles. Each flips the sign of |x> when f(x) = 1.


def constant_zero() -> QuantumCircuit:
    """f(0) = 0, f(1) = 0. Nothing is negated, so the oracle is empty."""
    return QuantumCircuit(1)


def constant_one() -> QuantumCircuit:
    """f(0) = 1, f(1) = 1. Both are negated, which is an overall minus sign."""
    qc = QuantumCircuit(1)
    qc.global_phase = math.pi
    return qc


def balanced_identity() -> QuantumCircuit:
    """f(0) = 0, f(1) = 1. Only |1> is negated, which is exactly what z does."""
    qc = QuantumCircuit(1)
    qc.z(0)
    return qc


def balanced_not() -> QuantumCircuit:
    """f(0) = 1, f(1) = 0. Only |0> is negated."""
    qc = QuantumCircuit(1)
    qc.x(0)
    qc.z(0)
    qc.x(0)
    return qc


def deutsch(oracle: QuantumCircuit) -> QuantumCircuit:
    """Build the one-query Deutsch circuit for `oracle`."""
    qc = QuantumCircuit(1)
    # TODO: Hadamard, then the oracle, then Hadamard, then measure everything.
    #       Insert the oracle exactly once, with qc.compose(oracle, inplace=True).
    return qc


def is_balanced(counts: dict[str, int]) -> bool:
    """Read the verdict: True if f is balanced, False if it is constant."""
    # TODO: go by the outcome that occurred most often. 1 means balanced, 0 constant.
    return False
