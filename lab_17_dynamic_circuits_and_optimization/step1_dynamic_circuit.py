from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_aer import AerSimulator

qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
dyn_qc = QuantumCircuit(qr, cr)

dyn_qc.h(0)
dyn_qc.measure(0, 0)

with dyn_qc.if_test((cr[0], 1)):
    dyn_qc.x(1)

dyn_qc.measure(1, 1)
sim = AerSimulator()
counts = sim.run(dyn_qc, shots=1000).result().get_counts()
print("Dynamic circuit output counts:", counts)
