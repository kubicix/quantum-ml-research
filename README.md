# Quantum Machine Learning and Applications

A research paper and a small experiment comparing classical and quantum machine learning. Graduation research project, Faculty of Technology, Kocaeli University (2025).

**Kubilay Birer**

<p align="center">
  <a href="paper/Quantum_Machine_Learning_and_Applications_2025_TR.pdf">
    <img src="assets/cover.png" width="280" alt="Cover of the paper: Kuantum Makine Öğrenmesi ve Uygulamaları">
  </a>
</p>

<p align="center">
  <a href="paper/Quantum_Machine_Learning_and_Applications_2025_TR.pdf"><b>📄 Read the paper (PDF, Turkish, 17 pages)</b></a>
</p>

> The paper is written in **Turkish**. An English summary is below.

---

## Contents

| Path | What it is |
|---|---|
| [`paper/Quantum_Machine_Learning_and_Applications_2025_TR.pdf`](paper/Quantum_Machine_Learning_and_Applications_2025_TR.pdf) | Final version of the paper (17 pages, IEEE-style, Turkish) |
| [`src/qml_vs_classical.py`](src/qml_vs_classical.py) | The classical vs. quantum (simulated) experiment from Section VII-E of the paper |
| [`benchmarks/`](benchmarks/) | Classical CPU benchmark scripts used to compare test machines |
| [`benchmarks/results/`](benchmarks/results/) | Benchmark output screenshots from the reference machine |

## About the paper

**Original title:** *Kuantum Makine Öğrenmesi ve Uygulamaları* (Quantum Machine Learning and Applications)

Quantum computers use superposition and entanglement to process information in ways classical computers cannot. Quantum machine learning (QML) applies these ideas to tasks such as classification, clustering, optimization and dimensionality reduction. The paper reviews the field and puts it in context:

- **Classical vs. quantum ML:** how information is represented, computational complexity, algorithm foundations, scalability, and hardware/software requirements
- **QML algorithms:** Quantum SVM (QSVM), Quantum Neural Networks (QNN), Quantum k-NN (QKNN), HHL, VQE and QAOA
- **Literature review and industry use:** chemistry and materials, finance, healthcare, logistics, energy
- **Current developments:** IBM and Google quantum roadmaps, and Türkiye's position in quantum research
- **Platforms:** a comparison of IBM Quantum Experience and Microsoft Azure Quantum
- **Experimental setup:** a small classical vs. quantum-simulated experiment on MNIST ([below](#the-experiment))
- **Reliability and security:** error correction, simulators, quantum cryptography and cybersecurity
- **Evaluation:** advantages, limitations and open research directions

**Keywords:** Quantum Computing, Quantum Machine Learning, QML, Quantum Mechanics, Cryptography, Artificial Intelligence, Data Analytics, IBM Quantum, Google, Türkiye

## The experiment

`src/qml_vs_classical.py` puts the same tiny slice of MNIST through a classical neural network and a quantum circuit simulator, and times both.

**Data:** 10 training and 5 test images from MNIST. Each image is cut to its first 16 pixels and L2-normalized, so it fits a 4-qubit amplitude embedding (2⁴ = 16 amplitudes).

| | Classical | Quantum (simulated) |
|---|---|---|
| Framework | TensorFlow / Keras | PennyLane, `default.qubit` simulator |
| Model | Dense(128, ReLU) → Dense(10, softmax) | 4 qubits: `AmplitudeEmbedding` + 2 × `BasicEntanglerLayers`, readout ⟨Z₀⟩ |
| What is timed | 10 epochs of training + evaluation | One forward pass over the 10 training samples |

**Results reported in the paper** (AMD Ryzen 5 7500F, 32 GB DDR5, RTX 4070 SUPER):

| Metric | Value |
|---|---|
| Classical training + evaluation time | 0.62 s |
| Quantum circuit forward pass time | 0.02 s |
| Classical test accuracy (5 samples) | 20% |
| Quantum accuracy | not evaluated |

### How to read these numbers

This is a proof-of-concept that shows how to build and run a quantum circuit next to a classical model. It is **not** evidence of quantum advantage:

- The two timings measure different work. The classical side trains for 10 epochs; the quantum side runs one forward pass with random, untrained weights.
- The quantum circuit runs on a classical CPU simulator, not on quantum hardware.
- With 10 training and 5 test samples, accuracy figures are not statistically meaningful.

A fair comparison would train both models on the same data with the same budget (for example a variational classifier trained with PennyLane's optimizers) and use a real train/test split. That is the natural next step for this work.

## Benchmarks

The `benchmarks/` scripts are classical CPU workloads written to compare the hardware of the machines used in the project. They are supplementary to the paper, which does not report them. Each script prints OS, CPU model, RAM and the elapsed time.

| Script | Workload |
|---|---|
| `system_info_benchmark.py` | Sum of 10⁷ integers (baseline) |
| `fibonacci_benchmark.py` | Recursive Fibonacci (n = 40) and many small Fibonacci calls |
| `sorting_benchmark.py` | Quick sort on 100k elements, bubble sort on 1000 × 1000-element arrays |
| `merge_quick_sort_benchmark.py` | Merge sort vs. quick sort |
| `matrix_benchmark.py` | Naive O(n³) 512 × 512 matrix multiplication and FFT on 2¹⁶ points |
| `graph_benchmark.py` | Dijkstra and Floyd–Warshall on random graphs |
| `numerical_integration_benchmark.py` | Trapezoidal and Simpson's rule integration |
| `tsp_benchmark.py` | Travelling Salesman Problem, 12 cities, dynamic programming + bitmasking |

Sample results on the reference machine (Windows, AMD Ryzen 5 7500F, 32 GB RAM), from `benchmarks/results/`:

| Benchmark | Time |
|---|---|
| Baseline integer sum | 0.25 s |
| Merge sort / Quick sort | 0.20 s / 0.16 s |
| 512 × 512 naive matrix multiplication | 45.56 s |
| FFT, 2¹⁶ points (10 runs) | 0.02 s |
| TSP, 12 cities (min. cost 156) | 0.02 s |

> The benchmark scripts keep their original Turkish comments and output labels (e.g. `Islemci Modeli` = CPU model, `Suresi` = duration).

## Running it

Python 3.10–3.12 is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Experiment (downloads MNIST through Keras on first run)
python src/qml_vs_classical.py

# Any benchmark
python benchmarks/tsp_benchmark.py
```

Timings depend on your hardware and library versions, so expect numbers different from the ones above. For cleaner comparisons, close background applications, switch to a high-performance power plan and average three runs.

## Tech stack

Python · PennyLane · TensorFlow / Keras · NumPy · psutil · py-cpuinfo

## Authors

Kubilay Birer is a co-author of the paper. This was a team graduation project; the full author list is on the first page of the paper.

## License

The code in `src/` and `benchmarks/` is released under the [MIT License](LICENSE). The paper in `paper/` is a co-authored academic work and is **not** covered by that license; all rights remain with its authors.
