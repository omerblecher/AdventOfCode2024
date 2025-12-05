

with open(r'C:\code\AdventOfCode2024\day9\input.txt', 'r') as f:
    line = f.read().strip()

id = 0
lst = []

for idx, ch in enumerate(line):
    count = int(ch)
    if idx % 2 == 0:
        lst.extend([id] * count)
        id += 1
    else:
        lst.extend(['.'] * count)

# Swapping ids to the left, dots to the right
left, right = 0, len(lst) - 1
while left < right:
    while left < right and lst[left] != '.':
        left += 1
    while left < right and lst[right] == '.':
        right -= 1
    if left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1

# Calculate the sum of index * digit (only for digits)
result = 0
for idx, val in enumerate(lst):
    if isinstance(val, int):
        result += idx * val

print(result)


