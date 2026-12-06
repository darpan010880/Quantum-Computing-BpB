from qiskit import QuantumCircuit

# Create a quantum circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Apply Hadamard gate (create |+⟩ state)
qc.h(0)       # |+⟩

# Apply Pauli-Z gate (phase flip)
qc.z(0)       # Phase flip

# Measure the qubit
qc.measure(0, 0)

# Draw the quantum circuit
qc.draw()