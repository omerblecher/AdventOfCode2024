import heapq

SIZE = 71
input_file = r"C:\code\AdventOfCode2024\day18\input.txt"

# Step 1: Initialize matrix
matrix = [["." for _ in range(SIZE)] for _ in range(SIZE)]

# Step 2: Apply the first 1024 blocked coordinates
with open(input_file) as f:
    lines = f.readlines()

for line in lines[:1024]:
    x, y = map(int, line.strip().split(','))
    if 0 <= x < SIZE and 0 <= y < SIZE:
        matrix[y][x] = "#"

# Step 3: Dijkstra with path tracking
def dijkstra_path(start, end):
    heap = [(0, start, [])]
    visited = set()
    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    while heap:
        cost, (x, y), path = heapq.heappop(heap)
        if (x, y) == end:
            return path + [(x, y)]
        if (x, y) in visited:
            continue
        visited.add((x, y))

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < SIZE and 0 <= ny < SIZE and matrix[ny][nx] == "." and (nx, ny) not in visited:
                heapq.heappush(heap, (cost + 1, (nx, ny), path + [(x, y)]))

    return None  # No path

# Step 4: Get initial path
start = (0, 0)
end = (70, 70)
path = dijkstra_path(start, end)

if path is None:
    print("Initial path not found (unexpected).")
    exit(1)

# Step 5: Keep blocking, but recalculate path only if the coordinate was in the path
path_tiles = set(path)

for line in lines[1024:]:
    x, y = map(int, line.strip().split(','))
    if 0 <= x < SIZE and 0 <= y < SIZE:
        matrix[y][x] = "#"  # Always block
        if (x, y) in path_tiles:
            new_path = dijkstra_path(start, end)
            if new_path is None:
                print(f"Blocking ({x},{y}) breaks the path.")
                break
            path_tiles = set(new_path)
