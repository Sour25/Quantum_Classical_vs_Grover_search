# Quantum Search and Performance Analysis System Using Grover's Algorithm

An interactive Streamlit dashboard that runs classical Linear Search and
Grover's quantum search on the same search space and the same target, shows
how each one works step by step, and compares their performance.

## Features
- Shared configuration: search space size (N = 2^n), target items, shots
- Classical Linear Search with a step-by-step trace
- Grover's Algorithm in Qiskit: Hadamard, oracle, diffusion, measurement
- Grover iteration experiment (including the theoretical optimum and overshoot)
- Depolarizing noise simulation: ideal vs noisy results
- Scaling analysis: queries vs search space size
- Experimental summary

## Tech stack
Python, Qiskit, Qiskit Aer, Streamlit, NumPy, Matplotlib

## Project structure
```
grover_dashboard/
├── app.py              # Streamlit dashboard
├── requirements.txt
├── core/
│   ├── classical.py    # linear search + trace
│   ├── grover.py       # circuit, oracle, diffusion, iteration trace
│   ├── noise.py        # depolarizing noise model
│   └── analysis.py     # scaling analysis
└── tests/
    └── test_classical.py
```

## Installation
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```powershell
streamlit run app.py
```
Then open http://localhost:8501

## Run tests
```powershell
pytest -v
```

## How queries are counted
- Classical: 1 comparison = 1 query
- Grover: 1 oracle application = 1 query
- Only query complexity and success probability are compared. Simulation run
  time is not used as evidence of quantum speedup.

## Limitations
- Uses simulation, not real quantum hardware
- Small search spaces only (n <= 8) because of simulation cost
- Only basic noise models (depolarizing)
- Covers Grover's Algorithm only

## Author
Your name, course name, year