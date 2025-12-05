import re

file_path = r'C:\code\AdventOfCode2024\day3\input.txt'

# Regex for valid mul(x,y) with no spaces, digits 1–3
mul_pattern = re.compile(r'mul\((\d{1,3}),(\d{1,3})\)')

# Read full content as one string
with open(file_path, 'r') as file:
    content = file.read()

total = 0
segments = []

# Initial scan: start from beginning to first don't()
start = 0
while True:
    dont_index = content.find("don't()", start)
    if dont_index == -1:
        # No more don't(): last segment is active from start to end
        segments.append(content[start:])
        break
    else:
        # Add active segment before don't()
        segments.append(content[start:dont_index])

        # Look for next do() after this don't()
        do_index = content.find("do()", dont_index)
        if do_index == -1:
            # No more do(): we are done
            break
        else:
            # Start next scan from after this do()
            start = do_index + len("do()")

# Extract and sum all mul(x,y) from valid segments
for segment in segments:
    for match in mul_pattern.finditer(segment):
        x, y = map(int, match.groups())
        total += x * y

print(f"Total sum of valid multiplications: {total}")
