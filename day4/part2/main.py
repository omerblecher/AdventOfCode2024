def count_x_mas_patterns(matrix):
    n_rows = len(matrix)
    n_cols = len(matrix[0])
    count = 0

    # Traverse every 3x3 window in the matrix
    for i in range(n_rows - 2):
        for j in range(n_cols - 2):
            if (matrix[i][j] == 'M' and         # top-left
                matrix[i][j+2] == 'S' and       # top-right
                matrix[i+1][j+1] == 'A' and     # center
                matrix[i+2][j] == 'M' and       # bottom-left
                matrix[i+2][j+2] == 'S'):       # bottom-right
                count += 1
            elif (matrix[i][j] == 'S' and         # top-left
                matrix[i][j+2] == 'M' and       # top-right
                matrix[i+1][j+1] == 'A' and     # center
                matrix[i+2][j] == 'S' and       # bottom-left
                matrix[i+2][j+2] == 'M'):       # bottom-right
                count += 1
            elif (matrix[i][j] == 'M' and         # top-left
                matrix[i][j+2] == 'M' and       # top-right
                matrix[i+1][j+1] == 'A' and     # center
                matrix[i+2][j] == 'S' and       # bottom-left
                matrix[i+2][j+2] == 'S'):       # bottom-right
                count += 1
            elif (matrix[i][j] == 'S' and         # top-left
                matrix[i][j+2] == 'S' and       # top-right
                matrix[i+1][j+1] == 'A' and     # center
                matrix[i+2][j] == 'M' and       # bottom-left
                matrix[i+2][j+2] == 'M'):       # bottom-right
                count += 1

    return count

# Load the matrix from file
file_path = r'C:\code\AdventOfCode2024\day4\input.txt'

with open(file_path, 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]

# Count patterns and print result
total = count_x_mas_patterns(matrix)
print(f"Total 'XMAS' X-shape patterns found: {total}")
