file_path = r'C:\code\AdventOfCode2024\day2\input.txt'

def is_valid(seq):
    diffs = [seq[i+1] - seq[i] for i in range(len(seq) - 1)]
    if all(1 <= abs(d) <= 3 for d in diffs):
        return all(d > 0 for d in diffs) or all(d < 0 for d in diffs)
    return False

valid_rows = 0

with open(file_path, 'r') as file:
    for line in file:
        if not line.strip():
            continue

        nums = list(map(int, line.strip().split()))

        if is_valid(nums):
            valid_rows += 1
        else:
            # Try removing each number and check
            found_valid = False
            for i in range(len(nums)):
                modified = nums[:i] + nums[i+1:]
                if is_valid(modified):
                    valid_rows += 1
                    found_valid = True
                    break  # Only one removal allowed

print(f"Number of valid rows (with at most one removal): {valid_rows}")
