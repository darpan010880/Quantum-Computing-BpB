from qiskit import QuantumCircuit
from qiskit.visualization import plot_histogram

# Create a 2-qubit quantum circuit
qc = QuantumCircuit(2, 2)

# Apply H gate to qubit 0 (create superposition)
qc.h(0)

# Apply T gate to qubit 0 (phase rotation)
qc.t(0)

# Apply CNOT gate (entangle qubit 0 and 1)
qc.cx(0, 1)

# Measure both qubits
qc.measure([0, 1], [0, 1])

# Draw the circuit
qc.draw()