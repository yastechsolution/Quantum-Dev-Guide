import numpy as np
from qiskit.quantum_info import SparsePauliOp
from scipy.linalg import expm

J, h, t_total = 1.0, 0.5, 1.0
H_op = SparsePauliOp.from_list([('ZZ', -J), ('XI', -h), ('IX', -h)])
exact_U = expm(-1j * H_op.to_matrix() * t_total)
exact_state = exact_U @ np.array([1, 0, 0, 0])
print(f"Exact probability for |00>: {abs(exact_state[0])**2:.4f}")
