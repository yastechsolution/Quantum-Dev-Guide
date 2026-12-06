import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

np.random.seed(42)
n_bits = 16
alice_bits = np.random.randint(2, size=n_bits)
alice_bases = np.random.randint(2, size=n_bits)
bob_bases = np.random.randint(2, size=n_bits)
eve_bases = np.random.randint(2, size=n_bits)

sim = AerSimulator()
bob_intercepted_results = []

for bit, a_base, e_base, b_base in zip(alice_bits, alice_bases, eve_bases, bob_bases):
    qc_eve = QuantumCircuit(1, 1)
    if bit == 1: qc_eve.x(0)
    if a_base == 1: qc_eve.h(0)
    if e_base == 1: qc_eve.h(0)
    qc_eve.measure(0, 0)
    eve_measured = int(list(sim.run(qc_eve, shots=1).result().get_counts().keys())[0])

    qc_bob = QuantumCircuit(1, 1)
    if eve_measured == 1: qc_bob.x(0)
    if e_base == 1: qc_bob.h(0)
    if b_base == 1: qc_bob.h(0)
    qc_bob.measure(0, 0)
    bob_intercepted_results.append(int(list(sim.run(qc_bob, shots=1).result().get_counts().keys())[0]))

sifted_alice = [alice_bits[i] for i in range(n_bits) if alice_bases[i] == bob_bases[i]]
sifted_bob = [bob_intercepted_results[i] for i in range(n_bits) if alice_bases[i] == bob_bases[i]]
eve_qber = sum(a != b for a, b in zip(sifted_alice, sifted_bob)) / len(sifted_alice)
print(f"QBER with Eve Intercept-Resend: {eve_qber:.2%}")
