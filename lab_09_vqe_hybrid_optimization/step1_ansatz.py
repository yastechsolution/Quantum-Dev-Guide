from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta = Parameter('theta')
ansatz = QuantumCircuit(2)
ansatz.ry(theta, 0)
ansatz.cx(0, 1)
print(ansatz)
