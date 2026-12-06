from scipy.optimize import minimize
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.quantum_info import Statevector, SparsePauliOp

h2_hamiltonian = SparsePauliOp.from_list([
    ('II', -1.0523732), ('IZ', 0.3979374),
    ('ZI', -0.3979374), ('ZZ', -0.0112801), ('XX', 0.1809312)
])

theta = Parameter('theta')
ansatz = QuantumCircuit(2)
ansatz.x(0)
ansatz.ry(theta, 1)
ansatz.cx(1, 0)

def h2_energy(params):
    bound_circ = ansatz.assign_parameters({theta: params[0]})
    state = Statevector.from_instruction(bound_circ)
    return state.expectation_value(h2_hamiltonian).real

res = minimize(h2_energy, [0.1], method='COBYLA')
print(f"Optimized parameter theta: {res.x[0]:.4f}")
print(f"H2 Ground-State Energy: {res.fun:.4f} Hartree")
