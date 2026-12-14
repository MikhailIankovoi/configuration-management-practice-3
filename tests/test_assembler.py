import pytest

from src.assembler import parse_program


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