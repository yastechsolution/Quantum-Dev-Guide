from scipy.optimize import minimize
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.quantum_info import Statevector, SparsePauliOp

hamiltonian = SparsePauliOp.from_list([('ZZ', 1.0), ('XX', 1.0)])
theta = Parameter('theta')
ansatz = QuantumCircuit(2)
ansatz.ry(theta, 0)
ansatz.cx(0, 1)

def cost_func(params):
    bound_circ = ansatz.assign_parameters({theta: params[0]})
    state = Statevector.from_instruction(bound_circ)
    return state.expectation_value(hamiltonian).real

res = minimize(cost_func, [0.0], method='COBYLA')
print(f"Optimal parameter theta: {res.x[0]:.4f}")
print(f"Calculated ground state energy: {res.fun:.4f}")
