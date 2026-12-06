from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

dj_qc = QuantumCircuit(3, 2)
dj_qc.x(2)
dj_qc.h(2)
dj_qc.h(0)
dj_qc.h(1)
dj_qc.cx(0, 2)
dj_qc.cx(1, 2)
dj_qc.h(0)
dj_qc.h(1)
dj_qc.measure([0, 1], [0, 1])

sim = AerSimulator()
counts = sim.run(dj_qc, shots=1000).result().get_counts()
print("Deutsch-Jozsa measurement counts:", counts)
