from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

secret_string = "101"
n = len(secret_string)
bv_qc = QuantumCircuit(n + 1, n)

bv_qc.x(n)
bv_qc.h(n)
for i in range(n):
    bv_qc.h(i)

for i, bit in enumerate(reversed(secret_string)):
    if bit == '1':
        bv_qc.cx(i, n)

for i in range(n):
    bv_qc.h(i)

bv_qc.measure(range(n), range(n))

sim = AerSimulator()
counts = sim.run(bv_qc, shots=1000).result().get_counts()
print(f"Secret string recovered: {list(counts.keys())[0]}")
