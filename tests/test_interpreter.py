from src.assembler import parse_program, encode_program
from src.interpreter import decode_command, execute_program


def test_decode_command():
    data = bytes.fromhex("C0 3F 01 00")
    assert decode_command(data) == {"A": 192, "B": 319}


def test_load():
    code = encode_program(parse_program("LOAD 42"))
    accumulator, memory = execute_program(code)
    assert accumulator == 42


def test_store():
    code = encode_program(parse_program("LOAD 42\nSTORE 10"))
    accumulator, memory = execute_program(code)
    assert memory[10] == 42


def test_read():
    source = "LOAD 42\nSTORE 10\nLOAD 0\nREAD 10"
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    assert accumulator == 42


def test_copy_array():
    source = (
        "LOAD 15\nSTORE 0\n"
        "LOAD 25\nSTORE 1\n"
        "LOAD 35\nSTORE 2\n"
        "READ 0\nSTORE 3\n"
        "READ 1\nSTORE 4\n"
        "READ 2\nSTORE 5"
    )
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    assert memory == {0: 15, 1: 25, 2: 35, 3: 15, 4: 25, 5: 35}


def test_lt_less():
    source = "LOAD 10\nSTORE 0\nLOAD 17\nLT 0"
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    assert memory == {0: 1}


def test_lt_equal():
    source = "LOAD 17\nSTORE 0\nLOAD 17\nLT 0"
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    assert memory == {0: 0}


def test_lt_greater():
    source = "LOAD 25\nSTORE 0\nLOAD 17\nLT 0"
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    assert memory == {0: 0}


def test_lt_accumulator():
    source = "LOAD 10\nSTORE 0\nLOAD 17\nLT 0"
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)
    expected = 17
    assert accumulator == expected