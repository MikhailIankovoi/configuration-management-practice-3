import argparse
from pathlib import Path

from assembler import parse_program, encode_program


def main():
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ, вариант 29"
    )
    parser.add_argument("source", help="Исходный файл")
    parser.add_argument("output", help="Выходной бинарный файл")
    parser.add_argument(
        "--test", action="store_true", help="Режим тестирования"
    )

    args = parser.parse_args()

    try:
        source_text = Path(args.source).read_text(encoding="utf-8")
        commands = parse_program(source_text)
        machine_code = encode_program(commands)
        Path(args.output).write_bytes(machine_code)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Размер бинарного файла: {len(machine_code)} байт")

    if args.test:
        for command in commands:
            data = encode_program([command])
            print(", ".join(f"0x{byte:02X}" for byte in data))


if __name__ == "__main__":
    main()