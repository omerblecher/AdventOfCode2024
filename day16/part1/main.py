import heapq

# Define directions and their movement deltas
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Right, Down, Left, Up

def read_grid(filename):
    with open(filename, 'r') as f:
        grid = [list(line.strip()) for line in f]
    return grid

def find_pos(grid, char):
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c == char:
                return (i, j)
    return None

def in_bounds(i, j, grid):
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])

def is_open(cell):
    return cell == '.' or cell == 'E'

def dijkstra(grid, start, end):
    heap = []
    visited = set()

    # Start facing right (direction index 0), with cost 0
    heapq.heappush(heap, (0, start[0], start[1], 0))  # (cost, i, j, direction)

    while heap:
        cost, i, j, dir_idx = heapq.heappop(heap)

        if (i, j) == end:
            return cost

        state = (i, j, dir_idx)
        if state in visited:
            continue
        visited.add(state)

        # Move forward in current direction
        di, dj = DIRS[dir_idx]
        ni, nj = i + di, j + dj
        if in_bounds(ni, nj, grid) and is_open(grid[ni][nj]):
            heapq.heappush(heap, (cost + 1, ni, nj, dir_idx))

        # Rotate left and right
        for delta in [-1, 1]:
            new_dir = (dir_idx + delta) % 4
            heapq.heappush(heap, (cost + 1000, i, j, new_dir))

    return -1  # If no path found

# Main execution
if __name__ == '__main__':
    filepath = r'C:\code\AdventOfCode2024\day16\input.txt'
    grid = read_grid(filepath)
    start = find_pos(grid, 'S')
    end = find_pos(grid, 'E')

    if start and end:
        result = dijkstra(grid, start, end)
        print(f'Minimum cost from S to E: {result}')
    else:
        print('Start or End position not found.')
