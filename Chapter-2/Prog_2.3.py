from qiskit import QuantumCircuit

# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)

# Apply CNOT gate (Oracle: f(x) = x)
qc.cx(0, 1)

# Draw the quantum circuit
qc.draw('mpl')