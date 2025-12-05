def parse_rules_and_data(file_path):
    rules = []
    data_lines = []

    with open(file_path, 'r') as file:
        lines = [line.strip() for line in file if line.strip()]

    for line in lines:
        if '|' in line:
            a, b = line.split('|')
            rules.append((a, b))
        else:
            data_lines.append(line)

    return set(rules), data_lines


def is_valid_line(values, rule_set):
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if (values[j], values[i]) in rule_set:
                return False
    return True


def sort_line_according_to_rules(values, rule_set):
    changed = True
    while changed:
        changed = False
        for i in range(len(values)):
            for j in range(i + 1, len(values)):
                if (values[j], values[i]) in rule_set:
                    # Rule violation: swap and restart
                    values[i], values[j] = values[j], values[i]
                    changed = True
                    break  # restart from outer loop
            if changed:
                break
    return values



def sum_middle_of_fixed_invalid_lines(file_path):
    rule_set, data_lines = parse_rules_and_data(file_path)
    total = 0

    for line in data_lines:
        values = line.split(',')
        if not is_valid_line(values, rule_set):
            fixed = sort_line_according_to_rules(values.copy(), rule_set)
            middle = len(fixed) // 2
            total += int(fixed[middle])

    return total


# Run it
file_path = r'C:\code\AdventOfCode2024\day5\input.txt'
result = sum_middle_of_fixed_invalid_lines(file_path)
print(f"Total sum of middle elements from fixed invalid lines: {result}")
