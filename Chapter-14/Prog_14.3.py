!pip install qiskit

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, SparsePauliOp
import numpy as np

features = np.array([0.8, 0.3, 1.1])

qc = QuantumCircuit(3)
for i, val in enumerate(features):
    qc.ry(val, i)

qc.cx(0, 1)
qc.cx(1, 2)
qc.rz(0.5, 2)

state = Statevector.from_instruction(qc)
obs = SparsePauliOp.from_list([("ZIZ", 1.0)])
diagnostic_score = np.real(state.expectation_value(obs))

print("Diagnostic score:", round(diagnostic_score, 4))
print(qc.draw())
