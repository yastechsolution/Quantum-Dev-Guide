from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

cz_qc = QuantumCircuit(2)
cz_qc.h(0)
cz_qc.h(1)
cz_qc.cz(0, 1)

state = Statevector.from_instruction(cz_qc)
print("Statevector after CZ:")
print(state)
