# !pip install qiskit

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def feature_state(features):
    qc = QuantumCircuit(2)
    qc.ry(features[0], 0)
    qc.ry(features[1], 1)
    qc.cx(0, 1)
    return Statevector.from_instruction(qc)

# Two toy patient biomarker profiles
x = np.array([0.4, 1.2])
z = np.array([0.5, 1.0])

sx = feature_state(x)
sz = feature_state(z)

kernel = abs(np.vdot(sx.data, sz.data))**2
print("Quantum similarity (kernel) =", round(kernel, 4))
