def parse_rules_and_data(file_path):
    rules = []
    data_lines = []

    with open(file_path, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]

    # Separate rules and data
    for line in lines:
        if '|' in line:
            a, b = line.split('|')
            rules.append((a, b))
        else:
            data_lines.append(line)

    return rules, data_lines


def is_valid_line(values, rule_set):
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            # If a "must come before" rule is violated
            if (values[j], values[i]) in rule_set:
                return False
    return True


def sum_middle_of_valid_lines(file_path):
    rules, data_lines = parse_rules_and_data(file_path)
    rule_set = set(rules)  # Faster lookup
    total = 0

    for line in data_lines:
        values = line.split(',')
        if is_valid_line(values, rule_set):
            mid = len(values) // 2
            total += int(values[mid])

    return total


# Run it
file_path = r'C:\code\AdventOfCode2024\day5\input.txt'
result = sum_middle_of_valid_lines(file_path)
print(f"Total sum of middle elements from valid lines: {result}")
