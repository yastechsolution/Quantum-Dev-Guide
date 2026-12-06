from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

folded_qc = QuantumCircuit(2, 2)
folded_qc.h(0)
folded_qc.cx(0, 1)
folded_qc.cx(0, 1)  # Gate folding for noise amplification
folded_qc.cx(0, 1)
folded_qc.measure([0, 1], [0, 1])

noise_model = NoiseModel()
noise_model.add_all_qubit_quantum_error(depolarizing_error(0.05, 2), ['cx'])
noisy_sim = AerSimulator(noise_model=noise_model)
counts = noisy_sim.run(folded_qc, shots=2000).result().get_counts()
print("Amplified noise counts (scale factor 3):", counts)
