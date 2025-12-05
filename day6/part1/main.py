
def find_arrow_position(matrix, target='^'):
    for i, row in enumerate(matrix):
        for j, char in enumerate(row):
            if char == target:
                return (i, j)
    return None  # if ^ is not found


def is_in_bound(next_pos, matrix):
    return 0 <= next_pos[0] < len(matrix) and 0 <= next_pos[1] < len(matrix[next_pos[0]])

file_path = r'C:\code\AdventOfCode2024\day6\input.txt'

with open(file_path, 'r') as file:
    matrix = [list(line.strip()) for line in file if line.strip()]


arrow_pos = find_arrow_position(matrix)
visited = set()
directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # Up, Right, Down, Left
pos_index = 0
visited.add(arrow_pos)
cur_pos = arrow_pos
cur_dir = directions[pos_index]


while is_in_bound((cur_pos[0] + cur_dir[0], cur_pos[1] + cur_dir[1]), matrix):
    next_pos = (cur_pos[0] + cur_dir[0], cur_pos[1] + cur_dir[1])
    if matrix[next_pos[0]][next_pos[1]] == '#':
        pos_index = (pos_index + 1) % 4
        cur_dir = directions[pos_index]
    else:
        visited.add(next_pos)
        cur_pos = next_pos



print(len(visited))