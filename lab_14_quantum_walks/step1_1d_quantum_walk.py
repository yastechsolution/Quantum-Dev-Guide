from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

walk_qc = QuantumCircuit(3, 2)
for _ in range(3):
    walk_qc.h(0)
    walk_qc.cx(0, 1)
    walk_qc.ccx(0, 1, 2)

walk_qc.measure([1, 2], [0, 1])
sim = AerSimulator()
counts = sim.run(walk_qc, shots=1000).result().get_counts()
print("Quantum walk position distribution:", counts)
