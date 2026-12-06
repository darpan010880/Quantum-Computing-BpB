from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.algorithms import GroundStateEigensolver
from qiskit.algorithms import VQE
from qiskit.primitives import Estimator
from qiskit.circuit.library import TwoLocal
from qiskit.algorithms.optimizers import COBYLA

# Step 1: Define molecule
driver = PySCFDriver(
    atom="H 0 0 0; H 0 0 0.74",
    basis="sto3g"
)

problem = driver.run()

# Step 2: Map to qubits
mapper = JordanWignerMapper()
qubit_op = mapper.map(problem.hamiltonian.second_q_op())

# Step 3: Ansatz
ansatz = TwoLocal(rotation_blocks='ry', entanglement_blocks='cz')

# Step 4: Optimizer
optimizer = COBYLA(maxiter=100)

# Step 5: VQE
vqe = VQE(Estimator(), ansatz, optimizer)

solver = GroundStateEigensolver(mapper, vqe)
result = solver.solve(problem)

print("Ground State Energy:", result.total_energies[0])
