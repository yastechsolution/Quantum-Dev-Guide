# Developer Notes

## Environment setup

Use a virtual environment to keep dependencies isolated:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install qiskit qiskit-aer numpy scipy matplotlib
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Verify the installation:

```bash
python -c "import qiskit, qiskit_aer, numpy, scipy; print('Environment ready')"
```

## Run all labs

Execute one script at a time. All commands below assume the current directory is the repository root.

### Lab 1 — Foundations

```bash
python lab_01_foundations/step1_circuit.py
python lab_01_foundations/step2_superposition.py
python lab_01_foundations/step3_simulator.py
python lab_01_foundations/step4_bloch_sphere.py
python lab_01_foundations/step5_bell_state.py
```

Expected focus: circuit construction, H gate, measurement, simulation, Bloch sphere, and Bell states.

### Lab 2 — Phase and interference

```bash
python lab_02_phase_and_interference/step1_cz_gate.py
python lab_02_phase_and_interference/step2_phase_kickback.py
python lab_02_phase_and_interference/step3_hadamard_sandwich.py
```

Expected focus: controlled-Z gates, phase kickback, and interference.

### Lab 3 — Query algorithms

```bash
python lab_03_query_algorithms/step2_deutsch_jozsa.py
python lab_03_query_algorithms/step3_bernstein_vazirani.py
```

Expected focus: oracle queries and recovering a hidden string.

### Lab 4 — Grover search

```bash
python lab_04_grover_search/step1_grover_2qubit.py
python lab_04_grover_search/step2_transpilation.py
```

Expected focus: amplitude amplification and circuit transpilation for a hardware basis.

### Lab 5 — QFT and phase estimation

```bash
python lab_05_qft_and_phase_estimation/step1_qft_3qubit.py
python lab_05_qft_and_phase_estimation/step2_qpe.py
```

Expected focus: Fourier transforms, controlled phases, and phase estimation.

### Lab 6 — Communication protocols

```bash
python lab_06_communication_protocols/step1_teleportation.py
python lab_06_communication_protocols/step2_superdense_coding.py
```

Expected focus: entanglement-based communication protocols.

### Lab 7 — Quantum error correction

```bash
python lab_07_error_correction/step1_bit_flip_code.py
```

Expected focus: encoding, error injection, syndrome measurement, and correction.

### Lab 8 — Noise and mitigation

```bash
python lab_08_noise_and_mitigation/step1_noisy_simulation.py
python lab_08_noise_and_mitigation/step2_gate_folding.py
```

Expected focus: depolarizing noise and gate-folding behavior.

### Lab 9 — VQE

```bash
python lab_09_vqe_hybrid_optimization/step1_ansatz.py
python lab_09_vqe_hybrid_optimization/step2_vqe_optimization.py
```

Expected focus: parameterized ansatz circuits and classical optimization.

### Lab 10 — QAOA

```bash
python lab_10_qaoa_optimization/step1_qaoa_maxcut.py
```

Expected focus: QAOA-style phase and mixer operations for a three-node problem.

### Lab 11 — Shor's algorithm

```bash
python lab_11_shors_algorithm/step1_shor_circuit.py
python lab_11_shors_algorithm/step2_continued_fractions.py
```

Expected focus: period-finding circuit output and extracting factors from a measured phase.

### Lab 12 — Quantum machine learning

```bash
python lab_12_quantum_machine_learning/step1_feature_map.py
python lab_12_quantum_machine_learning/step2_quantum_kernel.py
```

Expected focus: feature encoding and overlap-based quantum kernel similarity.

### Lab 13 — Quantum chemistry

```bash
python lab_13_quantum_chemistry/step1_h2_hamiltonian.py
python lab_13_quantum_chemistry/step2_h2_vqe.py
```

Expected focus: qubit Hamiltonians and variational estimation of H2 ground-state energy.

### Lab 14 — Quantum walks

```bash
python lab_14_quantum_walks/step1_1d_quantum_walk.py
python lab_14_quantum_walks/step2_symmetric_coin.py
```

Expected focus: coin operations and position registers in one-dimensional quantum walks.

### Lab 15 — BB84

```bash
python lab_15_quantum_key_distribution/step1_bb84_protocol.py
python lab_15_quantum_key_distribution/step2_eve_eavesdropping.py
```

Expected focus: basis reconciliation, QBER, and intercept-resend behavior.

### Lab 16 — Quantum dynamics

```bash
python lab_16_quantum_dynamics/step1_tfim_trotter.py
python lab_16_quantum_dynamics/step2_exact_comparison.py
```

Expected focus: Trotterized time evolution and comparison with exact matrix evolution.

### Lab 17 — Dynamic circuits

```bash
python lab_17_dynamic_circuits_and_optimization/step1_dynamic_circuit.py
python lab_17_dynamic_circuits_and_optimization/step2_circuit_optimization.py
```

Expected focus: mid-circuit measurement, conditional execution, and transpilation optimization levels.

## Development guidelines

- Keep each script independent and runnable with `python path/to/script.py`.
- Prefer deterministic seeds for repeatable simulated examples.
- Print concise, descriptive output that states the result and units when applicable.
- Avoid hard-coded absolute paths.
- When changing Qiskit APIs, test against the active virtual environment before committing.
- Use `python -m compileall` to check all Python files without executing them:

```bash
python -m compileall -q lab_* *.py
```

- Use `git diff` to review updates before committing:

```bash
git diff --stat
git diff
```

## Suggested dependencies

| Package | Purpose |
|---|---|
| `qiskit` | Circuit construction, transpilation, state vectors, and operators |
| `qiskit-aer` | Local simulation and noise models |
| `numpy` | Numerical arrays and constants |
| `scipy` | Optimization and matrix exponentiation |
| `matplotlib` | Circuit and Bloch-sphere visualization |

## Running plots on Linux

If `step4_bloch_sphere.py` reports no available GUI backend, install a desktop plotting backend or run it from a graphical environment:

```bash
python lab_01_foundations/step4_bloch_sphere.py
```
