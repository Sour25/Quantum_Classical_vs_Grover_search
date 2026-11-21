from qiskit import transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

def run(qc, shots=2048, p=0.0):
    if p > 0:
        nm = NoiseModel()
        nm.add_all_qubit_quantum_error(depolarizing_error(p, 1), ["u1","u2","u3","h","x","z"])
        nm.add_all_qubit_quantum_error(depolarizing_error(min(2*p, 1), 2), ["cx"])
        sim = AerSimulator(noise_model=nm)
    else:
        sim = AerSimulator()
    tqc = transpile(qc, sim)
    return sim.run(tqc, shots=shots).result().get_counts()