!pip install pennylane
import pennylane as qml
from pennylane import numpy as np

# Define quantum device
dev = qml.device("default.qubit", wires=1)

# Define quantum node
@qml.qnode(dev)
def circuit(theta):
    qml.RX(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

# Execute circuit
theta = 0.5
result = circuit(theta)

print(result)
print(qml.draw(circuit)(theta))
