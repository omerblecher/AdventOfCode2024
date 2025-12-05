
def find_arrow_position(matrix, target='^'):
    for i, row in enumerate(matrix):
        for j, char in enumerate(row):
            if char == target:
                return (i, j)
    return None  # if ^ is not found


def is_in_bound(next_pos, matrix):
    return 0 <= next_pos[0] < len(matrix) and 0 <= next_pos[1] < len(matrix[next_pos[0]])

def is_loop(matrix, arrow_pos):
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # Up, Right, Down, Left
    pos_index = 0
    visited_dir = set()
    cur_pos = arrow_pos
    cur_dir = directions[pos_index]
    while is_in_bound((cur_pos[0] + cur_dir[0], cur_pos[1] + cur_dir[1]), matrix):
        next_pos = (cur_pos[0] + cur_dir[0], cur_pos[1] + cur_dir[1])
        if matrix[next_pos[0]][next_pos[1]] == 'O' or  matrix[next_pos[0]][next_pos[1]] == '#':
            pos_dir = (next_pos[0], next_pos[1], cur_dir[0], cur_dir[1])
            if pos_dir in visited_dir:
                return True
            else:
                visited_dir.add(pos_dir)
                pos_index = (pos_index + 1) % 4
                cur_dir = directions[pos_index]

        else:

            cur_pos = next_pos
    return False

file_path = r'C:\code\AdventOfCode2024\day6\input.txt'

with open(file_path, 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]


arrow_pos = find_arrow_position(matrix)

num_of_loops = 0
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == '.':
            matrix[i][j] = 'O'
            if  is_loop(matrix, arrow_pos):
                num_of_loops = num_of_loops + 1
            matrix[i][j] = '.'
print(num_of_loops)
