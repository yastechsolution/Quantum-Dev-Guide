from qiskit import QuantumCircuit, transpile

redundant_qc = QuantumCircuit(2)
redundant_qc.h(0)
redundant_qc.h(0)
redundant_qc.cx(0, 1)
redundant_qc.cx(0, 1)
redundant_qc.x(1)

opt0 = transpile(redundant_qc, optimization_level=0)
opt3 = transpile(redundant_qc, optimization_level=3)

print(f"Level 0 Depth: {opt0.depth()}, Gates: {dict(opt0.count_ops())}")
print(f"Level 3 Depth: {opt3.depth()}, Gates: {dict(opt3.count_ops())}")
