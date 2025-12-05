import re


def parse_line(line):
    return list(map(int, re.findall(r'\d+', line)))


def min_total_cost(px, py, ax, ay, bx, by, cost_a=3, cost_b=1, max_presses=100):
    min_cost = float('inf')
    for a in range(max_presses + 1):
        for b in range(max_presses + 1):
            x = a * ax + b * bx
            y = a * ay + b * by
            if x == px and y == py:
                cost = a * cost_a + b * cost_b
                if cost < min_cost:
                    min_cost = cost
    return min_cost if min_cost != float('inf') else None


def main():
    file_path = r"C:\code\AdventOfCode2024\day13\input.txt"

    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    total_cost = 0
    unreachable_blocks = []

    for i in range(0, len(lines), 3):
        ax, ay = parse_line(lines[i])  # Button A
        bx, by = parse_line(lines[i + 1])  # Button B
        px, py = parse_line(lines[i + 2])  # Prize

        cost = min_total_cost(px, py, ax, ay, bx, by)

        if cost is None:
            unreachable_blocks.append(i // 3 + 1)
        else:
            total_cost += cost

    print("Total minimum cost:", total_cost)
    if unreachable_blocks:
        print("Unreachable prize blocks (1-based index):")
        print(unreachable_blocks)


if __name__ == '__main__':
    main()
