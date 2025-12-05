file_path = r'C:\code\AdventOfCode2024\day2\input.txt'

valid_rows = 0

with open(file_path, 'r') as file:
    for line in file:
        if not line.strip():
            continue

        nums = list(map(int, line.strip().split()))

        # Check differences between adjacent elements
        diffs = [nums[i+1] - nums[i] for i in range(len(nums) - 1)]

        # Check if all differences are between 1 and 3 (inclusive)
        if all(1 <= abs(d) <= 3 for d in diffs):
            # Check if the sequence is strictly increasing or decreasing
            if all(d > 0 for d in diffs) or all(d < 0 for d in diffs):
                valid_rows += 1

print(f"Number of valid rows: {valid_rows}")
