from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QuantumRandomNumber:
    """A measured quantum random bitstring and its count in the run."""

    bits: str
    count: int = 1


def bits_to_int(bits: str) -> int:
    validate_bits(bits)
    return int(bits, 2)


def bits_to_hex(bits: str) -> str:
    validate_bits(bits)
    width = max(1, (len(bits) + 3) // 4)
    return f"0x{int(bits, 2):0{width}x}"


def validate_bits(bits: str) -> None:
    if not bits:
        raise ValueError("bitstring cannot be empty")
    if any(bit not in "01" for bit in bits):
        raise ValueError("bitstring must contain only 0 and 1")


def build_qrng_circuit(bit_count: int):
    if bit_count < 1:
        raise ValueError("bit_count must be at least 1")

    try:
        from qiskit import ClassicalRegister, QuantumCircuit, QuantumRegister
    except ImportError as exc:
        raise RuntimeError(
            "Qiskit is not installed. Run: python -m pip install -r requirements.txt"
        ) from exc

    qubits = QuantumRegister(bit_count, "q")
    classical_bits = ClassicalRegister(bit_count, "c")
    circuit = QuantumCircuit(qubits, classical_bits)
    circuit.h(qubits)
    circuit.measure(qubits, classical_bits)
    return circuit


def generate_random_bits(
    bit_count: int = 8,
    samples: int = 1,
    seed: int | None = None,
) -> list[QuantumRandomNumber]:
    """Generate random bitstrings using a Qiskit Aer simulator."""

    if samples < 1:
        raise ValueError("samples must be at least 1")

    try:
        from qiskit import transpile
        from qiskit_aer import AerSimulator
    except ImportError as exc:
        raise RuntimeError(
            "Qiskit Aer is not installed. Run: python -m pip install -r requirements.txt"
        ) from exc

    circuit = build_qrng_circuit(bit_count)
    simulator = AerSimulator(seed_simulator=seed)
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=samples).result()
    counts = result.get_counts()

    output: list[QuantumRandomNumber] = []
    for bits, count in counts.items():
        normalized = bits.replace(" ", "")
        output.extend(QuantumRandomNumber(normalized, 1) for _ in range(count))
    return output
