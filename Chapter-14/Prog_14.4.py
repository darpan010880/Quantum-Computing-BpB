!pip install qiskit qiskit-nature pyscf

from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit.circuit.library import TwoLocal
from qiskit.primitives import StatevectorEstimator
from qiskit.quantum_info import SparsePauliOp
import numpy as np


# Build simple H2 molecule
driver = PySCFDriver(atom="H 0 0 0; H 0 0 0.74", basis="sto3g")
problem = driver.run()


mapper = JordanWignerMapper()
qubit_op = mapper.map(problem.hamiltonian.second_q_op())


print("Qubit Hamiltonian:")
print(qubit_op)
