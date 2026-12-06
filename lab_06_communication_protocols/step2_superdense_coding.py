from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

sdc_qc = QuantumCircuit(2, 2)
sdc_qc.h(0)
sdc_qc.cx(0, 1)
sdc_qc.z(0)
sdc_qc.x(0)
sdc_qc.cx(0, 1)
sdc_qc.h(0)
sdc_qc.measure([0, 1], [0, 1])

sim = AerSimulator()
counts = sim.run(sdc_qc, shots=1000).result().get_counts()
print("Superdense Coding decoded message:", counts)
