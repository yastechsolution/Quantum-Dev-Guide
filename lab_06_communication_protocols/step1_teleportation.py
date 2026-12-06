import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

teleport_qc = QuantumCircuit(3)
teleport_qc.ry(np.pi / 3, 0)
teleport_qc.h(1)
teleport_qc.cx(1, 2)
teleport_qc.cx(0, 1)
teleport_qc.h(0)
teleport_qc.cx(1, 2)
teleport_qc.cz(0, 2)

sv = Statevector.from_instruction(teleport_qc)
print("Teleportation statevector successfully generated.")
