import pytest

from quantum_qrng.qrng import bits_to_hex, bits_to_int, validate_bits


def test_bits_to_int():
    assert bits_to_int("0000") == 0
    assert bits_to_int("1011") == 11


def test_bits_to_hex_preserves_required_width():
    assert bits_to_hex("0001") == "0x1"
    assert bits_to_hex("00000001") == "0x01"
    assert bits_to_hex("11111111") == "0xff"


def test_validate_bits_rejects_empty_string():
    with pytest.raises(ValueError, match="empty"):
        validate_bits("")


def test_validate_bits_rejects_non_binary_text():
    with pytest.raises(ValueError, match="only 0 and 1"):
        validate_bits("1021")
