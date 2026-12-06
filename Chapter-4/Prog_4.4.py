from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
import itertools
import numpy as np

# ---- Steane code definition (matches the H given above) ----
# Row supports for H (as 1-based indices for readability)
row1 = [1, 4, 6, 7]
row2 = [2, 4, 5, 7]
row3 = [3, 5, 6, 7]

Z_rows = [row1, row2, row3]   # measure these for X errors
X_rows = [row1, row2, row3]   # same supports, but measured in X basis

# Precomputed dual-code (C2) words from rows of H:
C2_words = [
    "0000000",
    "1001011",
    "0101101",
    "0010111",
    "1100110",
    "1011100",
    "0111010",
    "1110001"
]

def basis_index(bitstr):
    # q0 is leftmost in qiskit little-endian statevectors; use consistent ordering
    # We'll map bitstr[0] -> qubit 0, ... bitstr[6] -> qubit 6
    idx = 0
    for b in bitstr:
        idx = (idx << 1) | int(b)
    return idx

# ---- Build circuit: 7 data qubits + 6 ancillas (3 for Z-syn, 3 for X-syn) ----
data = QuantumRegister(7, 'd')
ancZ = QuantumRegister(3, 'z')  # syndromes for Z-type checks (detect X errors)
ancX = QuantumRegister(3, 'x')  # syndromes for X-type checks (detect Z errors)

cz = ClassicalRegister(3, 'cz')
cx = ClassicalRegister(3, 'cx')

qc = QuantumCircuit(data, ancZ, ancX, cz, cx)

# --- Prepare |0_L> exactly by initializing the superposition over C2 ---
amps = np.zeros(2**7, dtype=complex)

for w in C2_words:
    amps[basis_index(w)] = 1 / np.sqrt(8)

qc.initialize(amps, data)

# --- Inject a single-qubit error for demonstration, e.g., Y on qubit 5 (index 4) ---
qc.y(data[4])

# --- Measure Z-type stabilizers (rows of H) onto ancZ ---
for k, row in enumerate(Z_rows):
    # Reset ancilla
    qc.reset(ancZ[k])

    for j in row:
        qc.cx(data[j-1], ancZ[k])  # j-1 for 0-based index

    qc.measure(ancZ[k], cz[k])

# --- Measure X-type stabilizers via H-sandwich onto ancX ---
for k, row in enumerate(X_rows):
    qc.reset(ancX[k])

    # Put the data qubits in X basis for this stabilizer
    for j in row:
        qc.h(data[j-1])

    for j in row:
        qc.cx(data[j-1], ancX[k])

    # Back to Z basis
    for j in row:
        qc.h(data[j-1])

    qc.measure(ancX[k], cx[k])

print(qc.draw(fold=120))