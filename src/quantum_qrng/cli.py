from __future__ import annotations

import argparse

from .qrng import QuantumRandomNumber, bits_to_hex, bits_to_int, generate_random_bits


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="quantum-qrng",
        description="Generate random values from a Qiskit quantum circuit.",
    )
    parser.add_argument(
        "-b",
        "--bits",
        type=int,
        default=8,
        help="number of random bits per sample",
    )
    parser.add_argument(
        "-s",
        "--samples",
        type=int,
        default=1,
        help="number of random samples to generate",
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=("int", "hex", "bits"),
        default="int",
        help="output format",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="optional simulator seed for reproducible demo output",
    )
    return parser


def format_sample(sample: QuantumRandomNumber, output_format: str) -> str:
    if output_format == "bits":
        return sample.bits
    if output_format == "hex":
        return bits_to_hex(sample.bits)
    return str(bits_to_int(sample.bits))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    samples = generate_random_bits(args.bits, args.samples, args.seed)
    for sample in samples:
        print(format_sample(sample, args.format))

    return 0
