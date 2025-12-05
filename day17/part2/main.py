# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def get_register_value(program, reg_value):
    if len(program) == 0:
        print(reg_value)
        return
    for i in range(8):
        new_reg_val = (reg_value << 3) | i
        shift = i ^ 1
        shift_val = new_reg_val >> shift
        xor_val = shift ^ 5
        check_val = (shift_val ^ xor_val) % 8
        if check_val == program[-1]:
            get_register_value(program[:-1], new_reg_val)





# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    get_register_value([2,4,1,1,7,5,1,5,0,3,4,3,5,5,3,0],0)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
