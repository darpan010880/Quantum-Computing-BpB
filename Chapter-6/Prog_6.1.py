from qiskit import QuantumCircuit, Aer, execute
from qiskit.quantum_info import Statevector
backend = Aer.get_backend('qasm_simulator')

# Prepare |Φ+> = (|00>+|11>)/√2
qc = QuantumCircuit(2,2)
qc.h(0); qc.cx(0,1)
sv = Statevector.from_instruction(qc)
print('Statevector:', sv)

# Measure Z ⊗ Z
m = qc.copy()
m.measure([0,1],[0,1])
res = execute(m, backend, shots=4096).result().get_counts()
print('Z-basis counts:', res)
6.4.2 Entanglement Entropy via Partial Trace
import numpy as np
from qiskit.quantum_info import partial_trace

rho_AB = sv.to_operator().data @ sv.data.conj().T   # pure state projector
rho_A = partial_trace(rho_AB, [1])
eigvals = np.linalg.eigvalsh(rho_A.data)
S = -np.sum([p*np.log2(p) for p in eigvals if p>1e-12])
print('S(ρ_A) =', S)
6.4.3 Noisy Channels and Bell-State Fidelity
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.quantum_info import Statevector, state_fidelity

def bell_fidelity_with_depolarizing(p):
    # Build circuit
    qc = QuantumCircuit(2)
    qc.h(0); qc.cx(0,1)
    # Noise
    noise = NoiseModel()
    noise.add_all_qubit_quantum_error(depolarizing_error(p,1), ['id','x','y','z','h'])
    noise.add_all_qubit_quantum_error(depolarizing_error(p,2), ['cx'])
    # Simulate statevector noiselessly (for target) and with noise via sampling
    target = Statevector.from_label('00')
    target = Statevector.from_instruction(qc)
    backend = Aer.get_backend('aer_simulator_statevector')
    noisy_backend = Aer.get_backend('aer_simulator')
    sv_noisy = Statevector.from_instruction(qc)  # approximate
    return state_fidelity(target, sv_noisy)

for p in [0.0, 0.01, 0.05, 0.1]:
    print(p, bell_fidelity_with_depolarizing(p))
6.4.4 Repetition Code (Bit‑Flip) with Majority Vote
from qiskit import QuantumCircuit, Aer, execute
import random

def encode_bitflip():
    qc = QuantumCircuit(3,3)
    qc.h(0)       # |+> logical input (for testing X error sensitivity)
    qc.cx(0,1); qc.cx(0,2)
    return qc

def inject_x_error(qc, p=0.1):
    for q in [0,1,2]:
        if random.random()<p:
            qc.x(q)
    return qc

def decode_and_measure(qc):
    # Majority vote by measuring each qubit in Z
    m = qc.copy()
    m.measure([0,1,2],[0,1,2])
    res = execute(m, Aer.get_backend('qasm_simulator'), shots=1024).result().get_counts()
    return res

qc = encode_bitflip()
qc = inject_x_error(qc, p=0.1)
counts = decode_and_measure(qc)
print(counts)
6.4.5 Toy Stabilizer Measurement (Parity Check)
from qiskit import QuantumCircuit, Aer, execute

# Measure Z0Z1 parity using ancilla 2
qc = QuantumCircuit(3,1)
qc.h(0); qc.h(1)
qc.cx(0,2); qc.cx(1,2)
qc.measure(2,0)
print(execute(qc, Aer.get_backend('qasm_simulator'), shots=1024).result().get_counts())
