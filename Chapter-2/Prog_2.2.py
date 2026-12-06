from qiskit import QuantumCircuit
# Create a quantum circuit with 2 qubits
qc = QuantumCircuit(2)
# Apply Hadamard gate to qubit 0
qc.h(0)
# Apply CNOT gate (control: qubit 0, target: qubit 1)
qc.cx(0, 1)
# Draw the quantum circuit
qc.draw('mpl')
