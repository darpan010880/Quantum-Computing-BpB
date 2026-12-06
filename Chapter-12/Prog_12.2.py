!pip install tensorflow_quantum
import tensorflow as tf
import tensorflow_quantum as tfq
import cirq
import sympy

qubit = cirq.GridQubit(0, 0)
theta = sympy.Symbol('theta')

circuit = cirq.Circuit(
    cirq.H(qubit),
    cirq.rx(theta)(qubit)
)

quantum_data = tfq.convert_to_tensor([circuit])

print(quantum_data)
print(quantum_data.shape)
print(quantum_data.dtype)
print(circuit)
