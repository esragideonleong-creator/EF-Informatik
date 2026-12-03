board = [
    [2, 4, 1, 8, 8],
    [4, 2, 8, 2, 1],
    [4, 4, 8, 4, 2],
    [2, 8, 1, 4, 1],
    [2, 4, 4, 4, 4]
]
def brett_anzeigen():
    for zeile in board:
        for zelle in zeile:
            print(' -', end='')
        print(' ')
        for zelle in zeile:
            print(f'|{zelle}', end='')
        print('|')

    for zelle in board[0]:
        print(' -', end='')
    print(' ')

def auswerten():
    pass



def koordinaten_eingeben():
    x_coordinate = int(input("Was ist die x-Koordinate der Zelle, die du ändern möchtest? (1-5): "))    
    y_coordinate = int(input("Was ist die y-Koordinate der Zelle, die du ändern möchtest? (1-5): "))
    return x_coordinate - 1, y_coordinate - 1


def play():
    while True:
        brett_anzeigen()

        x_coord, y_coord = koordinaten_eingeben()
        board[x_coord][y_coord] = ' '

        auswerten()

        brett_anzeigen()

play()

