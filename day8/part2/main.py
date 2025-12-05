import itertools

file_path = r'C:\code\AdventOfCode2024\day8\input.txt'

with open(file_path, 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]

rows, cols = len(matrix), len(matrix[0])
coords = {}

# Collect coordinates
for i in range(rows):
    for j in range(cols):
        char = matrix[i][j]
        if char != '.':
            coords.setdefault(char, []).append((i, j))

boundary_points = set()

# For each character, check all pairs and extend the vector in both directions
for positions in coords.values():
    for (x1, y1), (x2, y2) in itertools.combinations(positions, 2):
        boundary_points.add((x1, y1))
        boundary_points.add((x2, y2))
        dx, dy = abs(x2 - x1), abs(y2 - y1)
        first_x = x1 + dx if x1 > x2 else x1 - dx
        first_y = y1 + dy if y1 > y2 else y1 - dy
        while 0 <= first_x < rows and 0 <= first_y < cols:
            boundary_points.add((first_x, first_y))
            first_x = first_x  + dx if x1 > x2 else first_x  - dx
            first_y = first_y + dy if y1 > y2 else first_y - dy
        second_x = x2 + dx if x2 > x1 else x2 - dx
        second_y = y2 + dy if y2 > y1 else y2 - dy
        while 0 <= second_x < rows and 0 <= second_y < cols:
            boundary_points.add((second_x, second_y))
            second_x = second_x + dx if x2 > x1 else second_x - dx
            second_y = second_y + dy if y2 > y1 else second_y - dy



print(len(boundary_points))