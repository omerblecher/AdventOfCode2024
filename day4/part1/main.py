def count_word_in_lines(lines, word):
    count = 0
    rev_word = word[::-1]
    for line in lines:
        for i in range(len(line) - len(word) + 1):
            segment = line[i:i+len(word)]
            if segment == word or segment == rev_word:
                count += 1
    return count

def extract_diagonals(matrix):
    n_rows = len(matrix)
    n_cols = len(matrix[0])
    diagonals = []

    # ↘ Diagonals (i - j = constant)
    for d in range(-n_rows + 1, n_cols):
        diag = []
        for i in range(n_rows):
            j = i - d
            if 0 <= j < n_cols:
                diag.append(matrix[i][j])
        if len(diag) >= 4:
            diagonals.append(''.join(diag))

    # ↙ Diagonals (i + j = constant)
    for d in range(n_rows + n_cols - 1):
        diag = []
        for i in range(n_rows):
            j = d - i
            if 0 <= j < n_cols:
                diag.append(matrix[i][j])
        if len(diag) >= 4:
            diagonals.append(''.join(diag))

    return diagonals

# Read matrix from file
file_path = r'C:\code\AdventOfCode2024\day4\input.txt'

with open(file_path, 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]

# Extract all directions
rows = [''.join(row) for row in matrix]
cols = [''.join(col) for col in zip(*matrix)]
diagonals = extract_diagonals(matrix)

# Count "XMAS" and "SAMX"
target_word = "XMAS"
total = (
    count_word_in_lines(rows, target_word) +
    count_word_in_lines(cols, target_word) +
    count_word_in_lines(diagonals, target_word)
)

print(f"Total occurrences of '{target_word}' or its reverse: {total}")
