pip install qiskit qiskit-nature pyscf
from qiskit_nature.second_q.drivers import PySCFDriver

driver = PySCFDriver(
atom="H 0 0 0; H 0 0 0.74",
basis="sto3g"
)

problem = driver.run()
print(problem.hamiltonian)
from qiskit_nature.second_q.mappers import JordanWignerMapper

mapper = JordanWignerMapper()
qubit_hamiltonian = mapper.map(problem.hamiltonian.second_q_op())

print(qubit_hamiltonian)
from qiskit.algorithms import VQE
from qiskit.circuit.library import TwoLocal
from qiskit.algorithms.optimizers import COBYLA
from qiskit.primitives import Estimator

ansatz = TwoLocal(rotation_blocks='ry', entanglement_blocks='cz')

optimizer = COBYLA(maxiter=100)

vqe = VQE(Estimator(), ansatz, optimizer)

result = vqe.compute_minimum_eigenvalue(qubit_hamiltonian)

print("Ground State Energy:", result.eigenvalue)

# Dataset Example: Bond Length vs Energy Curve
import numpy as np

distances = np.linspace(0.5, 2.5, 8)
energies = []

for d in distances:
driver = PySCFDriver(atom=f"H 0 0 0; H 0 0 {d}", basis="sto3g")
problem = driver.run()
qubit_op = mapper.map(problem.hamiltonian.second_q_op())
result = vqe.compute_minimum_eigenvalue(qubit_op)
energies.append(result.eigenvalue.real)

print(energies)
