import argparse
import json
from pathlib import Path

from src.interpreter import execute_program


def save_dump(memory, output, start, end):
    """Сохраняет указанный диапазон памяти в JSON."""
    dump = {
        address: memory.get(address, 0)
        for address in range(start, end + 1)
    }

    Path(output).write_text(
        json.dumps(dump, indent=4), encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Интерпретатор УВМ, вариант 29"
    )
    parser.add_argument("source", help="Бинарный файл программы")
    parser.add_argument("output", help="Файл дампа памяти")
    parser.add_argument("start", type=int, help="Начальный адрес")
    parser.add_argument("end", type=int, help="Конечный адрес")
    args = parser.parse_args()

    try:
        machine_code = Path(args.source).read_bytes()
        accumulator, memory = execute_program(machine_code)
        save_dump(memory, args.output, args.start, args.end)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Аккумулятор: {accumulator}")
    print(f"Дамп памяти сохранён: {args.output}")


if __name__ == "__main__":
    main()