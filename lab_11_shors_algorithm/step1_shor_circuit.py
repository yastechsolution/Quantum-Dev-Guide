import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

shor_qc = QuantumCircuit(8, 4)
for q in range(4):
    shor_qc.h(q)
shor_qc.x(4)

shor_qc.cx(0, 5)
shor_qc.cx(0, 6)
shor_qc.cx(1, 4)
shor_qc.cx(1, 6)

shor_qc.swap(0, 3)
shor_qc.swap(1, 2)
for i in range(4):
    for j in range(i):
        shor_qc.cp(-np.pi / float(2 ** (i - j)), j, i)
    shor_qc.h(i)

shor_qc.measure(range(4), range(4))
sim = AerSimulator()
counts = sim.run(shor_qc, shots=1000).result().get_counts()
print("Shor period finding counts:", counts)
