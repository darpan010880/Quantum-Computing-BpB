from qiskit import QuantumCircuit

# Create a quantum circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Initialize the qubit in state |0⟩
qc.initialize([1, 0], 0)

# Apply Pauli-X gate (bit-flip)
qc.x(0)

# Measure the qubit
qc.measure(0, 0)

# Draw the quantum circuit
qc.draw()