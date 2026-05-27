number = 79
flag = 0
for i in range(1, 6):
    turn = int(input(f'luot {i}: '))
    if turn == number:
        print('chuc mung ban da doan trung')
        flag = 1
        break
    elif turn > number:
        print('so ban nhap dang lon hon so trung thuong')
    else:
        print('so ban nhap be hon so may man')
if flag == 0:
    print('ban da het luot')
