import game
from enums import *


def convent_x_y(mass):
    new_mass = []
    for y in range(len(mass)):
        line = []
        for x in range(len(mass[0])):
            line.append(mass[x][y])
        new_mass.append(line)
    return new_mass


def create_gaming_board_by_str(str):
    lines = str.split("\n")
    size = int(lines[0])
    mass = []
    for i in range(size):
        z = lines[i + 1].split()
        mass.append(list(z))
    mass = convent_x_y(mass)
    rez = game.game(size)

    color_map = {
        "empty": Color.EMPTY,
        "black": Color.BLACK,
        "white": Color.WHITE
    }

    for x in range(len(mass)):
        for y in range(len(mass[0])):
            rez.board[x][y] = color_map[mass[x][y]]
    return rez