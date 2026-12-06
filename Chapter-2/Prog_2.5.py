from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit.providers.basic_provider import BasicSimulator
from qiskit.quantum_info import Statevector

# Step 1: Create a 2-qubit quantum circuit
qc = QuantumCircuit(2, 2)

# Step 2: Apply basic operations
qc.x(0)       # Pauli-X (bit flip)
qc.h(1)       # Hadamard (superposition)
qc.z(1)       # Pauli-Z (phase flip)
qc.s(1)       # S gate (phase shift of π/2)

# Step 3: Apply T gate and CNOT to create entanglement
qc.t(1)
qc.cx(1, 0)   # Control: qubit 1, Target: qubit 0

# Step 4: Measurement
qc.measure([0, 1], [0, 1])