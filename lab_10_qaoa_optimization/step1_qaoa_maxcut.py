import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qaoa_qc = QuantumCircuit(3, 3)
qaoa_qc.h([0, 1, 2])

gamma = np.pi / 2
beta = np.pi / 4

qaoa_qc.rzz(gamma, 0, 1)
qaoa_qc.rzz(gamma, 1, 2)
qaoa_qc.rx(2 * beta, [0, 1, 2])
qaoa_qc.measure([0, 1, 2], [0, 1, 2])

sim = AerSimulator()
counts = sim.run(qaoa_qc, shots=1000).result().get_counts()
print("QAOA Max-Cut measurement counts:", counts)
