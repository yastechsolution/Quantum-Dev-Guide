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

x_sample = [0.6, 1.2]
circuit = create_feature_map(x_sample)
state = Statevector.from_instruction(circuit)
print("Feature map statevector amplitudes:")
print(np.round(state.data, 3))
