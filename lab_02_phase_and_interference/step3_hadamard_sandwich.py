import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

interf_qc = QuantumCircuit(1, 1)
interf_qc.h(0)
interf_qc.p(np.pi, 0)
interf_qc.h(0)
interf_qc.measure(0, 0)

sim = AerSimulator()
counts = sim.run(interf_qc, shots=1000).result().get_counts()
print("Interference output counts:", counts)
