import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

np.random.seed(42)
n_bits = 16
alice_bits = np.random.randint(2, size=n_bits)
alice_bases = np.random.randint(2, size=n_bits)
bob_bases = np.random.randint(2, size=n_bits)

bob_results = []
sim = AerSimulator()

for bit, a_base, b_base in zip(alice_bits, alice_bases, bob_bases):
    qc = QuantumCircuit(1, 1)
    if bit == 1: qc.x(0)
    if a_base == 1: qc.h(0)
    if b_base == 1: qc.h(0)
    qc.measure(0, 0)
    res = list(sim.run(qc, shots=1).result().get_counts().keys())[0]
    bob_results.append(int(res))

sifted_alice = [alice_bits[i] for i in range(n_bits) if alice_bases[i] == bob_bases[i]]
sifted_bob = [bob_results[i] for i in range(n_bits) if alice_bases[i] == bob_bases[i]]
qber = sum(a != b for a, b in zip(sifted_alice, sifted_bob)) / len(sifted_alice)
print(f"Sifted Key Length: {len(sifted_alice)} bits")
print(f"QBER without eavesdropper: {qber:.2%}")
