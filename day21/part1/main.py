# Step 1: All shortest paths from one numeric key to another
from collections import deque
from functools import cache

# --- Keypad Definitions ---

numeric_keypad = {
    '1': (2, 0), '2': (2, 1), '3': (2, 2),
    '4': (1, 0), '5': (1, 1), '6': (1, 2),
    '7': (0, 0), '8': (0, 1), '9': (0, 2),
    '0': (3, 1), 'A': (3, 2)
}
numeric_moves = [(-1, 0, '^'), (1, 0, 'v'), (0, -1, '<'), (0, 1, '>')]
numeric_forbidden = {(3, 0)}

directional_keypad = {
    '^': (0, 1), 'A': (0, 2),
    '<': (1, 0), 'v': (1, 1), '>': (1, 2)
}
directional_moves = [(-1, 0, '^'), (1, 0, 'v'), (0, -1, '<'), (0, 1, '>')]
directional_forbidden = {(0, 0)}

# --- Simplified BFS for Numeric Keypad ---
def bfs_paths(start_key, target_key):
    start = numeric_keypad[start_key]
    end = numeric_keypad[target_key]
    queue = deque([(start, "")])
    visited = {start: 0}
    results = []
    shortest_len = None

    while queue:
        (y, x), path_str = queue.popleft()

        if (y, x) == end:
            if shortest_len is None:
                shortest_len = len(path_str)
            if len(path_str) == shortest_len:
                results.append(path_str + 'A')
            continue

        if shortest_len is not None and len(path_str) > shortest_len:
            continue

        for dy, dx, move in numeric_moves:
            ny, nx = y + dy, x + dx
            if not (0 <= ny <= 3 and 0 <= nx <= 2) or (ny, nx) in numeric_forbidden:
                continue
            if (ny, nx) not in visited or visited[(ny, nx)] >= len(path_str) + 1:
                visited[(ny, nx)] = len(path_str) + 1
                queue.append(((ny, nx), path_str + move))

    return results

@cache
def all_shortest_numeric_paths():
    result = {}
    for src in numeric_keypad:
        for dst in numeric_keypad:
            result[(src, dst)] = bfs_paths(src, dst)
    return result

# --- Simplified BFS for Directional Keypad ---
@cache
def all_shortest_directional_key_to_key_paths():
    paths = {}
    for src_key, (sy, sx) in directional_keypad.items():
        queue = deque([((sy, sx), "")])
        visited = { (sy, sx): 0 }
        results = {}
        shortest_found = {}

        while queue:
            (y, x), path_str = queue.popleft()

            for key, (ky, kx) in directional_keypad.items():
                if (y, x) == (ky, kx):
                    if key not in results:
                        results[key] = []
                    if key not in shortest_found or len(path_str) == shortest_found[key]:
                        results[key].append(path_str + 'A')
                        shortest_found[key] = len(path_str)

            for dy, dx, move in directional_moves:
                ny, nx = y + dy, x + dx
                if 0 <= ny <= 1 and 0 <= nx <= 2 and (ny, nx) not in directional_forbidden:
                    if (ny, nx) not in visited or visited[(ny, nx)] >= len(path_str) + 1:
                        visited[(ny, nx)] = len(path_str) + 1
                        queue.append(((ny, nx), path_str + move))

        for dst_key, move_list in results.items():
            paths[(src_key, dst_key)] = move_list
    return paths






# Generate the data
numeric_paths = all_shortest_numeric_paths()
directional_paths = all_shortest_directional_key_to_key_paths()

@cache
def create_shortest_paths(use_numeric, str):
    matrix = numeric_paths if use_numeric else directional_paths
    if len(str) == 2:
        return matrix[(str[0], str[1])]
    next_shorts = create_shortest_paths(use_numeric, str[1:])
    cur_short_paths = matrix[(str[0], str[1])]

    return [a + b for a in cur_short_paths for b in next_shorts]

def create_shortest_paths_from_numeric(str):
    cur_list = create_shortest_paths(True, 'A' + str)
    for i in range(2):
        new_seq = []
        for seq in cur_list:
            new_seq.extend(create_shortest_paths(False, 'A' + seq))
            min_len = min(len(s) for s in new_seq)

            # Collect all strings with that minimum length
            cur_list = [s for s in new_seq if len(s) == min_len]
    return cur_list

sum = 0
with open(r'C:\code\AdventOfCode2024\day21\input.txt', 'r') as lines:
    for line in lines:
        if len(line.strip()) > 0:
            seq = create_shortest_paths_from_numeric(line.strip())
            sum += int(line.strip()[:-1]) * len(seq[0])


print(sum)
