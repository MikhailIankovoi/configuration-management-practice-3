import argparse
from pathlib import Path

from assembler import parse_program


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
    except (OSError, ValueError) as error:
        parser.error(str(error))

    if args.test:
        for command in commands:
            print(f"A={command['A']}, B={command['B']}")
    else:
        print(f"Разобрано команд: {len(commands)}")


if __name__ == "__main__":
    main()