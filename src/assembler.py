OPCODES = {
    "LOAD": 192,
    "READ": 30,
    "STORE": 64,
    "LT": 109,
}

OPERAND_BITS = {
    "LOAD": 17,
    "READ": 24,
    "STORE": 24,
    "LT": 24,
}


def parse_program(source_text):
    """Преобразует текст программы в список команд."""
    commands = []

    for line_number, line in enumerate(source_text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        if len(parts) != 2 or parts[0] not in OPCODES:
            raise ValueError(f"Неверная команда в строке {line_number}")

        name, operand_text = parts

        try:
            operand = int(operand_text)
        except ValueError as error:
            raise ValueError(
                f"Неверный операнд в строке {line_number}"
            ) from error

        maximum = (1 << OPERAND_BITS[name]) - 1
        if not 0 <= operand <= maximum:
            raise ValueError(f"Операнд вне диапазона: {line_number}")

        commands.append({"A": OPCODES[name], "B": operand})

    return commands

def encode_program(commands):
    """Преобразует список команд в машинный код."""
    result = b""

    for command in commands:
        value = command["A"] | (command["B"] << 8)
        result += value.to_bytes(4, "little")

    return result