from src.assembler import OPCODES, OPERAND_BITS

INSTRUCTION_SIZE = 4
OPCODE_BITS = 8
OPCODE_MASK = (1 << OPCODE_BITS) - 1


def decode_command(data):
    """Преобразует машинную команду в промежуточное представление."""
    value = int.from_bytes(data, "little")
    opcode = value & OPCODE_MASK
    operand = value >> OPCODE_BITS

    if opcode == OPCODES["LOAD"]:
        operand &= (1 << OPERAND_BITS["LOAD"]) - 1

    return {"A": opcode, "B": operand}


def execute_program(machine_code):
    """Выполняет машинные команды учебной виртуальной машины."""
    if len(machine_code) % INSTRUCTION_SIZE:
        raise ValueError("Некорректный размер машинного кода")

    accumulator = 0
    memory = {}

    for offset in range(0, len(machine_code), INSTRUCTION_SIZE):
        data = machine_code[offset:offset + INSTRUCTION_SIZE]
        command = decode_command(data)
        opcode = command["A"]
        operand = command["B"]

        if opcode == OPCODES["LOAD"]:
            accumulator = operand
        elif opcode == OPCODES["READ"]:
            accumulator = memory.get(operand, 0)
        elif opcode == OPCODES["STORE"]:
            memory[operand] = accumulator
        elif opcode == OPCODES["LT"]:
            memory[operand] = int(memory.get(operand, 0) < accumulator)
        else:
            raise ValueError(f"Неподдерживаемая команда: {opcode}")

    return accumulator, memory