from qiskit.quantum_info import SparsePauliOp

h2_hamiltonian = SparsePauliOp.from_list([
    ('II', -1.0523732),
    ('IZ',  0.3979374),
    ('ZI', -0.3979374),
    ('ZZ', -0.0112801),
    ('XX',  0.1809312)
])
print("H2 Molecule Qubit Hamiltonian:")
print(h2_hamiltonian)
