# Read and process the map and instructions
file_path = r"C:\code\AdventOfCode2024\day15\input.txt"

with open(file_path, 'r') as f:
    lines = f.read().splitlines()

# Separate map and instructions
map_lines = []
i = 0
while i < len(lines) and lines[i].startswith(('#', '.', '@', 'O')):
    map_lines.append(list(lines[i]))
    i += 1

directions = ''.join(lines[i:])  # Join all direction lines into a single string

# Find robot position
for r in range(len(map_lines)):
    for c in range(len(map_lines[0])):
        if map_lines[r][c] == '@':
            robot_pos = (r, c)

# Movement delta mapping
delta = {'^': (-1, 0), 'v': (1, 0), '>': (0, 1), '<': (0, -1)}

# Process each instruction
for d in directions:
    dr, dc = delta[d]
    r, c = robot_pos
    nr, nc = r + dr, c + dc

    if map_lines[nr][nc] == '.':
        # Move robot
        map_lines[r][c], map_lines[nr][nc] = '.', '@'
        robot_pos = (nr, nc)
    elif map_lines[nr][nc] == 'O':
        # Check if we can push boxes
        boxes = []
        while 0 <= nr < len(map_lines) and 0 <= nc < len(map_lines[0]) and map_lines[nr][nc] == 'O':
            boxes.append((nr, nc))
            nr += dr
            nc += dc
        if 0 <= nr < len(map_lines) and 0 <= nc < len(map_lines[0]) and map_lines[nr][nc] == '.':
            # Can push
            map_lines[r][c] = '.'
            map_lines[r + dr][c + dc] = '@'
            robot_pos = (r + dr, c + dc)
            # Move boxes
            for br, bc in reversed(boxes):
                map_lines[br + dr][bc + dc] = 'O'
                map_lines[br][bc] = '.'

# Compute GPS coordinates
gps_sum = 0
for r in range(len(map_lines)):
    for c in range(len(map_lines[0])):
        if map_lines[r][c] == 'O':
            gps_sum += 100 * r + c

print(gps_sum)
