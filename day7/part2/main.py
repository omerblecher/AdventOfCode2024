# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
def can_get_result(temp_result, nums, expected_result):
    if len(nums) == 0:
        return temp_result == expected_result
    return (can_get_result(temp_result + nums[0], nums[1:], expected_result) or
            can_get_result(temp_result * nums[0], nums[1:], expected_result) or
            can_get_result(int(str(temp_result) + str(nums[0])), nums[1:], expected_result))

def can_get_result(temp_result, nums, expected_result):
    if len(nums) == 0:
        return temp_result == expected_result
    return (can_get_result(temp_result + nums[0], nums[1:], expected_result) or
            can_get_result(temp_result * nums[0], nums[1:], expected_result) or
            can_get_result(int(str(temp_result) + str( nums[0])), nums[1:], expected_result))


# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    sum = 0

    #Define the file path
    file_path = r'C:\code\AdventOfCode2024\day7\input.txt'


    # Read the file and populate the lists
    with open(file_path, 'r') as file:
        for line in file:
            if line.strip():  # Skip empty lines
                number_str, list_str = line.split(':')
                number = int(number_str.strip())
                lst = list(map(int, list_str.strip().split()))
                if can_get_result(lst[0], lst[1:], number):
                    sum = sum + number

    print(sum)