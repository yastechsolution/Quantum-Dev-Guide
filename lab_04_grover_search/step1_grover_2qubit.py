from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

grover_qc = QuantumCircuit(2, 2)
grover_qc.h(0)
grover_qc.h(1)
grover_qc.cz(0, 1)
grover_qc.h([0, 1])
grover_qc.x([0, 1])
grover_qc.cz(0, 1)
grover_qc.x([0, 1])
grover_qc.h([0, 1])
grover_qc.measure([0, 1], [0, 1])

sim = AerSimulator()
counts = sim.run(grover_qc, shots=1000).result().get_counts()
print("Grover search counts:", counts)
