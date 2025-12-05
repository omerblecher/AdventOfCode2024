import re
from sympy import symbols, Eq, linsolve

def parse_line(line):
    return list(map(int, re.findall(r'\d+', line)))

def min_cost_exact(px, py, ax, ay, bx, by, cost_a=3, cost_b=1, offset=10**13):
    a, b = symbols('a b', integer=True)
    px += offset
    py += offset

    # Solve the system:
    # a * ax + b * bx = px
    # a * ay + b * by = py
    solution = linsolve([Eq(a * ax + b * bx, px), Eq(a * ay + b * by, py)], (a, b))

    if not solution:
        return None

    sol = list(solution)[0]
    a_val, b_val = sol[0], sol[1]

    if a_val.is_integer and b_val.is_integer and a_val >= 0 and b_val >= 0:
        return int(a_val * cost_a + b_val * cost_b)

    return None

def main():
    file_path = r'C:\code\AdventOfCode2024\day13\input.txt'
    total_cost = 0
    unreachable_blocks = []

    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    for i in range(0, len(lines), 3):
        ax, ay = parse_line(lines[i])
        bx, by = parse_line(lines[i+1])
        px, py = parse_line(lines[i+2])

        cost = min_cost_exact(px, py, ax, ay, bx, by)

        if cost is None:
            unreachable_blocks.append(i // 3 + 1)
        else:
            total_cost += cost

    print("✅ Total minimum cost (exact solution):", total_cost)
    if unreachable_blocks:
        print("❌ Unreachable blocks:", unreachable_blocks)

if __name__ == '__main__':
    main()
