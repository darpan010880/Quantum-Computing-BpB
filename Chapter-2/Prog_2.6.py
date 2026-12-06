from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

# Create a 1-qubit quantum circuit
qc = QuantumCircuit(1)

# Apply ONE Pauli gate at a time – uncomment to test each:

# qc.x(0)    # Pauli-X: flips |0⟩ ↔ |1⟩
# qc.y(0)    # Pauli-Y: flips |0⟩ ↔ i|1⟩ (adds phase)
qc.z(0)      # Pauli-Z: flips phase of |1⟩ (|0⟩ unchanged)

# Get statevector
state = Statevector.from_instruction(qc)
print("Statevector after applying gate:", state)

# Plot Bloch vector
qc.draw('mpl')
plot_bloch_multivector(state)