!pip install qiskit

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.circuit.library import QFT

# Example 2x2 image patch
patch = np.array([0.2, 0.6, 0.3, 0.7], dtype=float)
patch = patch / np.linalg.norm(patch)

# Encode patch amplitudes
state = Statevector(patch)

# Build circuit and initialize state
qc = QuantumCircuit(2)
qc.initialize(state.data, [0, 1])

# Apply QFT
qc.append(QFT(2), [0, 1])

# Save final statevector
final_state = Statevector.from_instruction(qc)

print("Input amplitudes:")
print(np.round(state.data, 4))
print("\nAfter QFT:")
print(np.round(final_state.data, 4))
print(qc.draw())
