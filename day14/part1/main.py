import re

# Constants
WIDTH = 101
HEIGHT = 103
SECONDS = 100

# Quadrant counters
a = b = c = d = 0

# Read the input file
with open(r'C:\code\AdventOfCode2024\day14\input.txt', 'r') as f:
    lines = [line.strip() for line in f if line.strip()]

for line in lines:
    # Extract numbers using regex
    x, y, vx, vy = map(int, re.findall(r'-?\d+', line))



    # Compute new positions
    pos_x = (x + vx * SECONDS) % WIDTH
    pos_y = (y + vy * SECONDS) % HEIGHT

    # Classify into quadrants
    if 0 <= pos_x < WIDTH // 2 and 0 <= pos_y < HEIGHT // 2:
        a += 1
    elif WIDTH // 2 + 1 <= pos_x < WIDTH and 0 <= pos_y < HEIGHT // 2:
        b += 1
    elif 0 <= pos_x < WIDTH // 2 and HEIGHT // 2 + 1 <= pos_y < HEIGHT:
        c += 1
    elif WIDTH // 2 + 1 <= pos_x < WIDTH and HEIGHT // 2 + 1 <= pos_y < HEIGHT:
        d += 1

# Output result
print("Result:", a * b * c * d)
