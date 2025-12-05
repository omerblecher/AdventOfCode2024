# Define the file path
file_path = r'C:\code\AdventOfCode2024\day1\input.txt'

# Initialize the lists
left = []
right = []

# Read the file and populate the lists
with open(file_path, 'r') as file:
    for line in file:
        if line.strip():  # Skip empty lines
            parts = line.strip().split()
            left.append(int(parts[0]))
            right.append(int(parts[1]))

# Sort both lists
left.sort()
right.sort()

# Calculate the sum of absolute differences
total_diff = sum(abs(r - l) for l, r in zip(left, right))

# Print the result
print(f"Total sum of absolute differences: {total_diff}")
