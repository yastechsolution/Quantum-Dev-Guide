from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qec_qc = QuantumCircuit(5, 3)
qec_qc.x(0)
qec_qc.cx(0, 1)
qec_qc.cx(0, 2)
qec_qc.x(1)  # Bit-flip error injection

qec_qc.cx(0, 3)
qec_qc.cx(1, 3)
qec_qc.cx(1, 4)
qec_qc.cx(2, 4)
qec_qc.measure([3, 4], [0, 1])
qec_qc.x(1)  # Conditional correction
qec_qc.measure(0, 2)

sim = AerSimulator()
counts = sim.run(qec_qc, shots=1000).result().get_counts()
print("Error correction readout:", counts)
