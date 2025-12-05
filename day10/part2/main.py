def read_matrix(file_path):
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    return {
        complex(i, j): int(c)
        for i, line in enumerate(lines)
        for j, c in enumerate(line)
    }

def count_tracks_from_zero(matrix, start):
    target_digits = list(range(1, 10))  # We're already at 0
    directions = [1, -1, 1j, -1j]
    count = 0

    def dfs(pos, idx):
        nonlocal count
        if idx == len(target_digits):
            if matrix[pos] == 9:
                count += 1
            return

        for d in directions:
            nxt = pos + d
            if nxt in matrix and matrix[nxt] == target_digits[idx]:
                dfs(nxt, idx + 1)

    if matrix[start] == 0:
        dfs(start, 0)

    return count

def total_path_count(matrix):
    total = 0
    for pos, val in matrix.items():
        if val == 0:
            total += count_tracks_from_zero(matrix, pos)
    return total

if __name__ == "__main__":
    path = r"C:\code\AdventOfCode2024\day10\input.txt"
    matrix = read_matrix(path)
    result = total_path_count(matrix)
    print(f"Total number of distinct 0→1→...→9 tracks: {result}")
