import heapq
from sys import maxsize

# Load maze
maze = open(r"C:\code\AdventOfCode2024\day16\input.txt").read().splitlines()
height, width = len(maze), len(maze[0])

# Direction encoding: UP, RIGHT, DOWN, LEFT
velocities = [(-1, 0), (0, 1), (1, 0), (0, -1)]

# Find start and end
for y, row in enumerate(maze):
    for x, ch in enumerate(row):
        if ch == 'S':
            start_pos = (y, x)
        elif ch == 'E':
            end_pos = (y, x)

# Track visited with minimal cost for (y, x, direction)
seen = [[[maxsize] * 4 for _ in range(width)] for _ in range(height)]

# Initialize heap with starting position facing RIGHT (direction = 1)
pq = [(0, start_pos[0], start_pos[1], 1, {(start_pos)})]  # (cost, y, x, dir, tile_set)

min_cost = maxsize
best_paths_tiles = []

while pq:
    cost, y, x, dir_idx, tiles = heapq.heappop(pq)

    # Early stop: don't process more expensive paths
    if cost > min_cost:
        break

    # Track the best known cost for this state
    if seen[y][x][dir_idx] < cost:
        continue
    seen[y][x][dir_idx] = cost

    # Reached the end
    if (y, x) == end_pos:
        # Include the end tile
        tiles_with_end = tiles | {(y, x)}
        if cost < min_cost:
            min_cost = cost
            best_paths_tiles = [tiles_with_end]
        elif cost == min_cost:
            best_paths_tiles.append(tiles_with_end)
        continue


    for new_dir in [(dir_idx + i) % 4 for i in [0, 1, 3]]:  # current, right, left

        dy, dx = velocities[new_dir]
        ny, nx = y + dy, x + dx

        # Must stay in bounds and avoid walls
        if 0 <= ny < height and 0 <= nx < width and maze[ny][nx] != '#':
            new_cost = cost + (1 if new_dir == dir_idx else 1001)
            new_tiles = tiles | {(y, x)}
            heapq.heappush(pq, (new_cost, ny, nx, new_dir, new_tiles))

# Combine all best paths
all_tiles = set()
for tset in best_paths_tiles:
    all_tiles.update(tset)

print(f'Number of tiles in at least one shortest path: {len(all_tiles)}')
