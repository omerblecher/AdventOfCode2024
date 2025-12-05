from collections import Counter

# Define the file path
file_path = r'C:\code\AdventOfCode2024\day1\input.txt'

# Initialize the lists
left = []
right = []

# Read the file and populate the lists
with open(file_path, 'r') as file:
    for line in file:
        if line.strip():
            parts = line.strip().split()
            left.append(int(parts[0]))
            right.append(int(parts[1]))

# Count occurrences of values in the right column
right_counter = Counter(right)

# Calculate the total sum
total = 0
for val in left:
    count = right_counter[val]
    total += val * count

# Print the result
print(f"Total sum of left values multiplied by their count in right: {total}")
