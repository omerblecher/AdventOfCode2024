with open(r'C:\code\AdventOfCode2024\day9\input.txt', 'r') as f:
    line = f.read().strip()

id = 0
cur_index = 0
ids_dict = {}
dots_dict = {}

# Step 1: Build ids_dict and dots_dict
for idx, ch in enumerate(line):
    count = int(ch)
    if idx % 2 == 0:
        ids_dict[id] = {'start_index': cur_index, 'size': count}
        id += 1
    else:
        dots_dict[cur_index] = count
    cur_index += count

# Step 2: Sort ids_dict (descending by id) and dots_dict (ascending by start index)
sorted_ids = sorted(ids_dict.items(), key=lambda x: -x[0])
sorted_dots = sorted(dots_dict.items())

# Step 3: Move ids to lowest possible dot blocks
final_blocks = {}
for id_val, id_info in sorted_ids:
    id_start = id_info['start_index']
    id_size = id_info['size']
    moved = False
    for dot_start, dot_size in sorted_dots:
        if dot_start < id_start and dot_size >= id_size:
            final_blocks[dot_start] = {'size': id_size, 'chr': id_val}
            dots_dict.pop(dot_start)
            if dot_size > id_size:
                dots_dict[dot_start + id_size] = dot_size - id_size
            sorted_dots = sorted(dots_dict.items())
            moved = True
            break  # Stop after moving this id
    if not moved:
        final_blocks[id_start] = {'size': id_size, 'chr': id_val}
# Step 4: Calculate the sum
result = 0
for start, info in final_blocks.items():
    for i in range(info['size']):
        result += (start + i) * info['chr']

print(result)