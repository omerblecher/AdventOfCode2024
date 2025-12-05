import re

file_path = r'C:\code\AdventOfCode2024\day3\input.txt'

# Regular expression to match patterns like mul(3,15), no spaces allowed
pattern = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)')

total = 0

with open(file_path, 'r') as file:
    for line in file:
        for match in pattern.finditer(line):
            x, y = map(int, match.groups())
            total += x * y

print(f"Total sum of all multiplications: {total}")
