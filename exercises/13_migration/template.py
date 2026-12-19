"""Exercise 13 - code from 2021 that no longer runs.

Run it once as-is to see how it fails, then modernise it:  qx run 13
"""

# TODO: these imports no longer exist on Qiskit 2.x. Replace them.
from qiskit import Aer, QuantumCircuit, execute

SHOTS = 1024

# This part still works. Leave the circuit as it is.
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# TODO: replace these four lines with the Qiskit 2.x way of running a circuit,
#       still with SHOTS shots. Leave the finished V2 result in `result` and the
#       counts dictionary in `counts`.
backend = Aer.get_backend("qasm_simulator")
job = execute(qc, backend, shots=SHOTS)
result = job.result()
counts = result.get_counts()
