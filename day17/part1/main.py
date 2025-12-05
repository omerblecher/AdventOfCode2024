from pathlib import Path

# Define the file path
file_path = Path("C:/code/AdventOfCode2024/day17/input.txt")

# Read file content
with file_path.open() as f:
    lines = f.read().splitlines()

# Parse register values
registers = {'A': 0, 'B': 0, 'C': 0}
for line in lines:
    if line.startswith("Register"):
        name, value = line.split(":")
        reg_name = name.split()[1]
        registers[reg_name] = int(value.strip())

# Parse the program
program_line = next(line for line in lines if line.startswith("Program:"))
program = list(map(int, program_line.replace("Program:", "").split(",")))

# Operand interpretation functions
def get_combo_value(op):
    if op in range(0, 4):
        return op
    elif op == 4:
        return registers['A']
    elif op == 5:
        return registers['B']
    elif op == 6:
        return registers['C']
    else:
        raise ValueError("Invalid combo operand 7")

# Simulation
ip = 0
output = []

while ip < len(program):
    opcode = program[ip]
    operand = program[ip + 1] if ip + 1 < len(program) else 0

    if opcode == 0:  # adv
        val = get_combo_value(operand)
        if val == 0:
            result = registers['A']
        else:
            result = registers['A'] // (2 ** val)
        registers['A'] = result

    elif opcode == 1:  # bxl
        registers['B'] ^= operand

    elif opcode == 2:  # bst
        registers['B'] = get_combo_value(operand) % 8

    elif opcode == 3:  # jnz
        if registers['A'] != 0:
            ip = operand
            continue

    elif opcode == 4:  # bxc
        registers['B'] ^= registers['C']

    elif opcode == 5:  # out
        output.append(get_combo_value(operand) % 8)

    elif opcode == 6:  # bdv
        val = get_combo_value(operand)
        if val == 0:
            result = registers['A']
        else:
            result = registers['A'] // (2 ** val)
        registers['B'] = result

    elif opcode == 7:  # cdv
        val = get_combo_value(operand)
        if val == 0:
            result = registers['A']
        else:
            result = registers['A'] // (2 ** val)
        registers['C'] = result

    else:
        raise ValueError(f"Unknown opcode: {opcode}")

    ip += 2

print(",".join(map(str, output)))
