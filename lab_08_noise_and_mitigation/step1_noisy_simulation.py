from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

bell_qc = QuantumCircuit(2, 2)
bell_qc.h(0)
bell_qc.cx(0, 1)
bell_qc.measure([0, 1], [0, 1])

noise_model = NoiseModel()
err_1 = depolarizing_error(0.01, 1)
err_2 = depolarizing_error(0.05, 2)
noise_model.add_all_qubit_quantum_error(err_1, ['h'])
noise_model.add_all_qubit_quantum_error(err_2, ['cx'])

noisy_sim = AerSimulator(noise_model=noise_model)
noisy_counts = noisy_sim.run(bell_qc, shots=2000).result().get_counts()
print("Noisy Bell state counts:", noisy_counts)
