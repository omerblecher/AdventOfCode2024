from collections import defaultdict

# Load the input
with open(r"C:\code\AdventOfCode2024\day25\input.txt") as f:
    raw_blocks = f.read().strip().split('\n\n')

# Height extraction that skips the top and bottom rows
def extract_heights(matrix, is_key):
    heights = [0] * 5
    for col in range(5):
        if is_key:
            for row in reversed(range(1, 6)):  # rows 1 to 5
                if matrix[row][col] == '#':
                    heights[col] += 1
                else:
                    break
        else:
            for row in range(1, 6):
                if matrix[row][col] == '#':
                    heights[col] += 1
                else:
                    break
    return tuple(heights)

# Classify blocks
keys = []
locks = []
for block in raw_blocks:
    lines = block.splitlines()
    if lines[0] == '.....' and lines[-1] == '#####':
        keys.append(extract_heights(lines, is_key=True))
    elif lines[0] == '#####' and lines[-1] == '.....':
        locks.append(extract_heights(lines, is_key=False))

# Get unique heights only
unique_keys = list(set(keys))
unique_locks = list(set(locks))
print (unique_keys)
print (unique_locks)

# Match keys to locks
unique_pairs = set()
for key in unique_keys:
    for lock in unique_locks:
        if all(key[i] + lock[i] < 6 for i in range(5)):
            unique_pairs.add((key, lock))

# Output the number of unique valid key-lock pairs
print(len(unique_pairs))
