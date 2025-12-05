import heapq

# Step 1: Create 71x71 matrix filled with "."
SIZE = 71
matrix = [["." for _ in range(SIZE)] for _ in range(SIZE)]

# Step 2: Read first 1024 lines of coordinates from file and fill "#" in matrix
input_file = r"C:\code\AdventOfCode2024\day18\input.txt"
with open(input_file) as f:
    for _ in range(1024):
        line = f.readline()
        if not line:
            break
        x, y = map(int, line.strip().split(','))
        if 0 <= x < SIZE and 0 <= y < SIZE:
            matrix[y][x] = "#"  # Note: y is row index, x is column index

# Step 3: Dijkstra's algorithm from (0,0) to (70,70)
def dijkstra(start, end):
    heap = [(0, start)]
    visited = set()
    directions = [(-1,0), (1,0), (0,-1), (0,1)]  # up, down, left, right

    while heap:
        cost, (x, y) = heapq.heappop(heap)
        if (x, y) == end:
            return cost
        if (x, y) in visited:
            continue
        visited.add((x, y))

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < SIZE and 0 <= ny < SIZE and matrix[ny][nx] == "." and (nx, ny) not in visited:
                heapq.heappush(heap, (cost + 1, (nx, ny)))

    return -1  # No path found

# Step 4: Print result
start = (0, 0)
end = (70, 70)
min_steps = dijkstra(start, end)
print("Minimum steps from (0,0) to (70,70):", min_steps)
