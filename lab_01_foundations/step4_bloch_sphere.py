from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

bloch_qc = QuantumCircuit(1)
bloch_qc.h(0)

state = Statevector.from_instruction(bloch_qc)
plot_bloch_multivector(state)
