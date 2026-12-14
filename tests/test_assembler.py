import pytest

from src.assembler import parse_program, encode_program


def test_spec_commands():
    source = (
        "LOAD 319\n"
        "READ 351\n"
        "STORE 194\n"
        "LT 974\n"
    )

    expected = [
        {"A": 192, "B": 319},
        {"A": 30, "B": 351},
        {"A": 64, "B": 194},
        {"A": 109, "B": 974},
    ]

    assert parse_program(source) == expected


def test_empty_lines():
    assert parse_program("\nLOAD 319\n\n") == [
        {"A": 192, "B": 319}
    ]


def test_unknown_command():
    with pytest.raises(ValueError):
        parse_program("ADD 10")


def test_invalid_operand():
    with pytest.raises(ValueError):
        parse_program("LOAD abc")


def test_out_of_range():
    with pytest.raises(ValueError):
        parse_program("LOAD 131072")


def test_encode_load():
    commands = parse_program("LOAD 319")
    assert encode_program(commands) == bytes.fromhex("C0 3F 01 00")


def test_encode_read():
    commands = parse_program("READ 351")
    assert encode_program(commands) == bytes.fromhex("1E 5F 01 00")


def test_encode_store():
    commands = parse_program("STORE 194")
    assert encode_program(commands) == bytes.fromhex("40 C2 00 00")


def test_encode_lt():
    commands = parse_program("LT 974")
    assert encode_program(commands) == bytes.fromhex("6D CE 03 00")