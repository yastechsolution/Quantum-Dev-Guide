import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qpe_qc = QuantumCircuit(4, 3)
qpe_qc.x(3)
for q in range(3):
    qpe_qc.h(q)

qpe_qc.cp(np.pi / 4, 0, 3)
qpe_qc.cp(np.pi / 2, 1, 3)
qpe_qc.cp(np.pi, 2, 3)

qpe_qc.swap(0, 2)
qpe_qc.h(2)
qpe_qc.cp(-np.pi / 2, 1, 2)
qpe_qc.h(1)
qpe_qc.cp(-np.pi / 4, 0, 2)
qpe_qc.cp(-np.pi / 2, 0, 1)
qpe_qc.h(0)

qpe_qc.measure([0, 1, 2], [0, 1, 2])

sim = AerSimulator()
counts = sim.run(qpe_qc, shots=1000).result().get_counts()
print("QPE Measurement counts:", counts)
