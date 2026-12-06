import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def create_feature_map(x):
    qc = QuantumCircuit(2)
    qc.h([0, 1])
    qc.rz(2 * x[0], 0)
    qc.rz(2 * x[1], 1)
    qc.cx(0, 1)
    qc.rz(2 * (np.pi - x[0]) * (np.pi - x[1]), 1)
    qc.cx(0, 1)
    return qc

def compute_quantum_kernel(x1, x2):
    sv1 = Statevector.from_instruction(create_feature_map(x1))
    sv2 = Statevector.from_instruction(create_feature_map(x2))
    return abs(np.vdot(sv1.data, sv2.data)) ** 2

k_ab = compute_quantum_kernel([0.6, 1.2], [0.8, 1.4])
print(f"Quantum Kernel Similarity: {k_ab:.4f}")
