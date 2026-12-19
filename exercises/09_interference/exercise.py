"""Exercise 09 - interference: amplitudes that cancel.

Fill in the TODOs, then run:  qx run 9
"""

from qiskit import QuantumCircuit

# TODO: add two Hadamards on qubit 0, so that qc_undo does nothing at all.
qc_undo = QuantumCircuit(1)


# TODO: the same two Hadamards with one phase gate between them, so that qc_flip
#       is a NOT. The middle gate must flip the sign of the |1> amplitude.
qc_flip = QuantumCircuit(1)


# TODO: suppose h just randomised the qubit, like a coin toss. Give the probability
#       of measuring 0 after two h gates under that model, not what you will measure.
coin_model_prediction = None
