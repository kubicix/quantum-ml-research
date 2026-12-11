"""
Classical vs. quantum (simulated) ML timing experiment on a tiny MNIST subset.

This is the experiment described in Section VII-E of the paper
(paper/Quantum_Machine_Learning_and_Applications_2025_TR.pdf).

What it measures:
  * Classical: wall-clock time to train a small Keras dense network
    for 10 epochs and evaluate it.
  * Quantum:   wall-clock time for a single forward pass of a 4-qubit
    PennyLane circuit (AmplitudeEmbedding + BasicEntanglerLayers) on the
    `default.qubit` simulator. The circuit weights are random and are NOT
    trained, so no quantum accuracy is reported.

Because the two timings measure different amounts of work, the printed
"time ratio" is illustrative only, not a quantum-advantage claim.
"""

import time

import numpy as np
import pennylane as qml
from pennylane.templates import AmplitudeEmbedding
from tensorflow.keras.datasets import mnist
from tensorflow.keras.layers import Dense, Input
from tensorflow.keras.models import Sequential

# Load MNIST and scale pixel values to [0, 1]
(X_train, y_train), (X_test, y_test) = mnist.load_data()
X_train = X_train.reshape(-1, 784) / 255.0
X_test = X_test.reshape(-1, 784) / 255.0

# Shrink the problem: 10 training / 5 test samples, first 16 pixels each
# (16 features = 2^4 amplitudes, which fits a 4-qubit amplitude embedding)
X_train = X_train[:10, :16]
X_test = X_test[:5, :16]


def normalize_data(X):
    norm = np.linalg.norm(X, axis=1, keepdims=True)
    norm[norm == 0] = 1  # avoid division by zero for all-black rows
    return X / norm


X_train = normalize_data(X_train)
X_test = normalize_data(X_test)

# --- Classical model ---------------------------------------------------------
start_time = time.time()
model = Sequential([
    Input(shape=(16,)),
    Dense(128, activation="relu"),
    Dense(10, activation="softmax"),
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train[:10], epochs=10, verbose=0)
_, accuracy_classic = model.evaluate(X_test, y_test[:5], verbose=0)
classic_time = time.time() - start_time

# --- Quantum circuit (simulated) ---------------------------------------------
n_qubits = 4
dev = qml.device("default.qubit", wires=n_qubits)


def quantum_circuit(inputs, weights):
    AmplitudeEmbedding(inputs, wires=range(n_qubits), normalize=True)
    qml.templates.BasicEntanglerLayers(weights, wires=range(n_qubits))
    return qml.expval(qml.PauliZ(0))


n_layers = 2
weights = np.random.normal(0, np.pi, (n_layers, n_qubits))
qlayer = qml.QNode(quantum_circuit, dev)


def quantum_model(X):
    return np.array([qlayer(x, weights) for x in X])


start_time = time.time()
quantum_predictions = quantum_model(X_train[:10])
quantum_time = time.time() - start_time

# --- Results -----------------------------------------------------------------
time_ratio = classic_time / quantum_time if quantum_time > 0 else float("inf")

print(f"Classical accuracy: {accuracy_classic:.2f}, time: {classic_time:.2f} s")
print(f"Quantum forward pass time: {quantum_time:.2f} s (no training, accuracy not evaluated)")
print(f"Time ratio (classical / quantum): {time_ratio:.2f}x")
