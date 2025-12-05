def read_matrix(file_path):
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    return {
        complex(i, j): int(c)
        for i, line in enumerate(lines)
        for j, c in enumerate(line)
    }

def find_valid_paths(matrix, start):
    target_digits = list(range(1, 10))  # Starting from 1 (0 is already at start)
    directions = [1, -1, 1j, -1j]
    result_9_positions = set()

    def dfs(pos, idx, seen):
        if idx == len(target_digits):
            if matrix[pos] == 9:
                result_9_positions.add(pos)
            return

        for d in directions:
            nxt = pos + d
            if nxt in matrix and matrix[nxt] == target_digits[idx] and nxt not in seen:
                dfs(nxt, idx + 1, seen | {nxt})

    if matrix[start] == 0:
        dfs(start, 0, {start})  # start with idx=0 (we look for digit 1 next)

    return len(result_9_positions)

def count_total_paths(matrix):
    total = 0
    for pos, val in matrix.items():
        if val == 0:
            total += find_valid_paths(matrix, pos)
    return total

if __name__ == "__main__":
    path = r"C:\code\AdventOfCode2024\day10\input.txt"
    matrix = read_matrix(path)
    result = count_total_paths(matrix)
    print(f"Total number of valid 0→1→...→9 paths: {result}")
