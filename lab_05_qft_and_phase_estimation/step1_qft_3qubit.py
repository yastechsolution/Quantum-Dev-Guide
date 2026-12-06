import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qft_qc = QuantumCircuit(3)
qft_qc.h(0)
qft_qc.cp(np.pi / 2, 1, 0)
qft_qc.cp(np.pi / 4, 2, 0)
qft_qc.h(1)
qft_qc.cp(np.pi / 2, 2, 1)
qft_qc.h(2)
qft_qc.swap(0, 2)

state = Statevector.from_instruction(qft_qc)
print("QFT Statevector amplitudes:")
print(np.round(state.data, 3))
