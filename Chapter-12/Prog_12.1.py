# Quantum Kernel Classifier in Qiskit
!pip install qiskit qiskit-machine-learning
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.preprocessing import MinMaxScaler
from qiskit.circuit.library import ZZFeatureMap
from qiskit.primitives import StatevectorSampler
from qiskit_machine_learning.state_fidelities import ComputeUncompute
from qiskit_machine_learning.kernels import FidelityQuantumKernel

# 1. Create a small binary classification dataset
X, y = make_classification(
    n_samples=40,
    n_features=2,
    n_redundant=0,
    n_informative=2,
    n_clusters_per_class=1,
    random_state=42
)

# 2. Scale features to [0, 1]
scaler = MinMaxScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# 3. Define a quantum feature map
feature_map = ZZFeatureMap(feature_dimension=2, reps=2)

# 4. Define fidelity-based quantum kernel
sampler = StatevectorSampler()
fidelity = ComputeUncompute(sampler=sampler)
quantum_kernel = FidelityQuantumKernel(
    fidelity=fidelity,
    feature_map=feature_map
)

# 5. Compute kernel matrices
kernel_train = quantum_kernel.evaluate(x_vec=X_train)
kernel_test = quantum_kernel.evaluate(x_vec=X_test, y_vec=X_train)

# 6. Train classical SVM on quantum kernel
svc = SVC(kernel="precomputed")
svc.fit(kernel_train, y_train)

# 7. Test accuracy
accuracy = svc.score(kernel_test, y_test)
print("Quantum Kernel Classifier Accuracy:", accuracy)
