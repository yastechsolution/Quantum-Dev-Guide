from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

grover_qc = QuantumCircuit(2, 2)
grover_qc.h([0, 1])
grover_qc.cz(0, 1)
grover_qc.h([0, 1])
grover_qc.x([0, 1])
grover_qc.cz(0, 1)
grover_qc.x([0, 1])
grover_qc.h([0, 1])

sim = AerSimulator()
hardware_basis = ['cx', 'id', 'rz', 'sx', 'x']
transpiled_qc = transpile(grover_qc, backend=sim, basis_gates=hardware_basis, optimization_level=3)
print("Transpiled gate operations:", dict(transpiled_qc.count_ops()))
print("Transpiled circuit depth:", transpiled_qc.depth())
