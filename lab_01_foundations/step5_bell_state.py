from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

bell_qc = QuantumCircuit(2, 2)
bell_qc.h(0)
bell_qc.cx(0, 1)
bell_qc.measure([0, 1], [0, 1])

simulator = AerSimulator()
bell_counts = simulator.run(bell_qc, shots=1000).result().get_counts()
print("Bell State counts:", bell_counts)
