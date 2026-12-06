from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

kick_qc = QuantumCircuit(2, 1)
kick_qc.x(1)
kick_qc.h(1)
kick_qc.h(0)
kick_qc.cx(0, 1)
kick_qc.h(0)
kick_qc.measure(0, 0)

sim = AerSimulator()
counts = sim.run(kick_qc, shots=1000).result().get_counts()
print("Phase kickback counts for control qubit:", counts)
