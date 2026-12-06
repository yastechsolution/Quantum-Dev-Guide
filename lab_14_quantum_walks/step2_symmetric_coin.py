from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

sym_qc = QuantumCircuit(3, 2)
sym_qc.h(0)
sym_qc.s(0)

for _ in range(3):
    sym_qc.h(0)
    sym_qc.cx(0, 1)
    sym_qc.ccx(0, 1, 2)

sym_qc.measure([1, 2], [0, 1])
sim = AerSimulator()
counts = sim.run(sym_qc, shots=1000).result().get_counts()
print("Symmetric walk counts:", counts)
