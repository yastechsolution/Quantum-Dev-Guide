from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

J, h, t_total, n_steps = 1.0, 0.5, 1.0, 4
dt = t_total / n_steps
trotter_qc = QuantumCircuit(2, 2)

for _ in range(n_steps):
    trotter_qc.rzz(-2 * J * dt, 0, 1)
    trotter_qc.rx(-2 * h * dt, 0)
    trotter_qc.rx(-2 * h * dt, 1)

trotter_qc.measure([0, 1], [0, 1])
sim = AerSimulator()
counts = sim.run(trotter_qc, shots=1000).result().get_counts()
print("Trotterized TFIM evolution counts:", counts)
