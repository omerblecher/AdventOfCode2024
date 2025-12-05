
from collections import Counter

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    with open(r'C:\code\AdventOfCode2024\day11\input.txt', 'r') as file:
        # Read the first line
        line = file.readline()

        # Strip leading/trailing whitespace and split by space
        items_list = line.strip().split()

    for _ in range(25):

        new_list = []
        for i in range(len(items_list)):
            length = len(items_list[i])
            if items_list[i] == '0':
                new_list.append('1')
            elif length % 2 == 0:
                new_list.append(str(int(items_list[i][:length // 2])))
                new_list.append(str(int(items_list[i][length // 2:])))
            else:
                new_list.append(str(int(items_list[i]) * 2024))

        items_list = new_list


    dict = Counter(items_list)
    print(dict)

    print(len(items_list))
