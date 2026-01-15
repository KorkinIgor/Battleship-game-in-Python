import time

field_ls = [[x for x in " A B C D E F G H I J"]]
building_ship = False


def data_validation(ls):
    return len(ls) == 2 and ls[0] in "ABCDEFGHIJ" and ls[1] in "1 23456789 10"

def convert(ls):
    ls[0] = int(str(int(ls[0], 21)+1)[-1]) if ls[0] != "J" else 10
    ls[1] = int(ls[1])
    return ls

def building_field():
    for i in range(1, 11):
        row = [str(i) if i != 10 else str("X")]
        for g in range(10):
            row.append("* ")
        field_ls.append(row)
    for row in field_ls:
        s = ""
        for el in row:
            s += f"{el}"
        print(s)

def check(ls):
    #ls[0] - НОМЕР СТОЛБА
    #ls[1] - НОМЕР РЯДА
    if 1 not in [ls[0], ls[1]] and 10 not in [ls[0], ls[1]]:
        for i in range(ls[0]-1, ls[0]+2):
            for g in range(ls[1]-1, ls[1]+2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 1 and ls[1] != 10 and ls[1] != 1:
        for i in range(ls[0], ls[0]+2):
            for g in range(ls[1]-1, ls[1] + 2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 10 and ls[1] != 10 and ls[1] != 1:
        for i in range(ls[0]-1, ls[0]+1):
            for g in range(ls[1] - 1, ls[1] + 2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[1] == 1 and ls[0] != 10 and ls[0] != 1:
        for i in range(ls[0]-1, ls[0]+2):
            for g in range(ls[1], ls[1] + 2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[1] == 10 and ls[0] != 10 and ls[0] != 1:
        for i in range(ls[0]-1, ls[0]+2):
            for g in range(ls[1]-1, ls[1] + 1):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 1 and ls[1] == 1:
        for i in range(ls[0], ls[0]+2):
            for g in range(ls[1], ls[1] + 2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 10 and ls[1] == 1:
        for i in range(ls[0]-1, ls[0]+1):
            for g in range(ls[1], ls[1] + 2):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 1 and ls[1] == 10:
        for i in range(ls[0], ls[0]+2):
            for g in range(ls[1]-1, ls[1] + 1):
                if field_ls[g][i] != "* ":
                    return False
        return True
    if ls[0] == 10 and ls[1] == 10:
        for i in range(ls[0]+1, ls[0]+1):
            for g in range(ls[1]-1, ls[1] + 1):
                if field_ls[g][i] != "* ":
                    return False
        return True

def single_1_ships():
    print("Поставьте 4 однопалубных корабля на поле(напишите координаты по очереди)")
    count = 0
    while count != 4:
        coordinates = input().split(" ")
        if data_validation(coordinates):
            coordinates = convert(coordinates)
            if check([coordinates[0], coordinates[1]]):
                field_ls[coordinates[1]][coordinates[0]] = "К "
                show_field()
                count += 1
            else:
                print("Переходи, занято")
        else:
            print("Укажите корекртные значения")

def single_2_ships():
    print("Поставьте 3 двухпалбуных корабля на поле(напишите координаты по очереди), сначала координаты начала корабля, затем конца")
    count = 0
    while count != 3:
        coordinates_start = input().split(" ")
        coordinates_finsh = input().split(" ")
        if data_validation(coordinates_start) and data_validation(coordinates_finsh):
            coordinates_ship = sorted([convert(coordinates_start), convert(coordinates_finsh)])
            if (abs(coordinates_ship[0][0] - coordinates_ship[1][0]) == 1 and abs(coordinates_ship[0][1] - coordinates_ship[1][1]) == 0) or (abs(coordinates_ship[0][0] - coordinates_ship[1][0]) == 0 and abs(coordinates_ship[0][1] - coordinates_ship[1][1]) == 1):
                generate_ls = []
                for i in range(coordinates_ship[0][0], coordinates_ship[1][0]+1):
                    for g in range(coordinates_ship[0][1], coordinates_ship[1][1] + 1):
                        generate_ls.append([i, g])
                if all([check(el) for el in generate_ls]):
                    for i in generate_ls:
                        field_ls[i[1]][i[0]] = "К "
                    show_field()
                    count += 1
                else:
                    print("Занято")
            else:
                print("Координаты корабля не коректны, переходи")

def show_field():
    for row in field_ls:
        s = ""
        for el in row:
            s += f"{el}"
        print(s)
building_field()
time.sleep(0.5)
building_ship = True

while building_ship:
    single_2_ships()
    building_ship = False

