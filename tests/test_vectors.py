from pathlib import Path

from src.assembler import parse_program, encode_program
from src.interpreter import execute_program


def check_vector(filename, expected):
    """Проверяет результат поэлементного сравнения вектора."""
    source = Path(__file__).with_name(filename).read_text(
        encoding="utf-8"
    )
    code = encode_program(parse_program(source))
    accumulator, memory = execute_program(code)

    assert memory == dict(enumerate(expected))


def test_vector_1():
    check_vector("vector_1.asm", [1, 0, 0, 1, 0, 1, 0, 1])


def test_vector_2():
    check_vector("vector_2.asm", [1, 1, 1, 1, 1, 1, 1, 1])


def test_vector_3():
    check_vector("vector_3.asm", [0, 0, 0, 0, 0, 0, 0, 0])