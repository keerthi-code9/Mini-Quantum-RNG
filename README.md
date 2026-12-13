# Mini Quantum Random Number Generator

A small Qiskit project that generates random bits by preparing qubits in
superposition and measuring them on a local simulator.

## What It Does

Each qubit starts in `|0>`. A Hadamard gate puts it into an equal superposition
of `|0>` and `|1>`, and measurement collapses it to a classical random bit.
Running several qubits gives a random bitstring that can be converted to an
integer or hexadecimal token.

## Project Layout

```text
.
├── pyproject.toml
├── requirements.txt
├── README.md
├── src/
│   └── quantum_qrng/
│       ├── __init__.py
│       ├── cli.py
│       └── qrng.py
└── tests/
    └── test_qrng.py
```

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

Generate one 16-bit random integer:

```powershell
python -m quantum_qrng --bits 16
```

Generate five 8-bit values as hexadecimal:

```powershell
python -m quantum_qrng --bits 8 --samples 5 --format hex
```

Show raw measured bits:

```powershell
python -m quantum_qrng --bits 32 --format bits
```

## Run Tests

```powershell
python -m pip install -e .[dev]
python -m pytest
```

## Notes

- This project uses `qiskit-aer` for a local simulator, so it does not require
  an IBM Quantum account.
- Simulator randomness is suitable for learning and demos, not cryptographic
  key generation.
