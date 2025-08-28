import random
from enums import *


class hard_bot:
    def __init__(self, color, board_size):
        self.board_size = board_size
        self.board = [[Color.EMPTY for y in range(board_size)] for x in range(board_size)]
        self.color = color
        if color == Color.WHITE:
            self.color_player = Color.BLACK
        else:
            self.color_player = Color.WHITE

    def make_move(self, game):
        self.board = game.board
        win_move = self.find_win_move()
        if not (win_move is None):
            game.make_move(win_move[0], win_move[1])
            return game
        moves = self.get_all_correct_move()
        i = random.randint(0, len(moves)-1)
        game.make_move(moves[i][0], moves[i][1])
        return game

    def get_all_correct_move(self):
        rez = []
        for x in range(self.board_size):
            for y in range(self.board_size):
                if self.board[x][y] == Color.EMPTY:
                    rez.append((x, y))
        return rez

    def find_win_move(self):
        min_count = 3
        max_count = 0
        rez = None
        for color in [self.color, self.color_player]:
            reverse_сolor = Color.BLACK
            if color == Color.BLACK:
                reverse_сolor = Color.WHITE
            for x in range(self.board_size):
                for y in range(self.board_size):
                    if self.board[x][y] != color:
                        continue
                    for dx in range(-1, 2):
                        for dy in range(-1, 2):
                            count = 1
                            if color == self.color:
                                count = 3
                            target_cell = None
                            if abs(dx) + abs(dy) == 0:
                                continue
                            for i in range(1, 5):
                                new_x, new_y = x + dx * i, y + dy * i
                                if not (0 <= new_x < self.board_size and 0 <= new_y < self.board_size):
                                    count = -1
                                    break
                                if self.board[new_x][new_y] == reverse_сolor:
                                    count = -1
                                    break
                                if self.board[new_x][new_y] == color:
                                    count += 1
                                else:
                                    if target_cell is None:
                                        target_cell = (new_x, new_y)
                                if target_cell is None:
                                    continue
                                new_x, new_y = target_cell
                                if (self.board[new_x][new_y] != Color.EMPTY):
                                    continue
                                if count >= 5:
                                    return target_cell
                                if count >= min_count and color == self.color_player:
                                    count += 3

                                if count > max_count:
                                    max_count = count
                                    rez = target_cell
        if max_count >= min_count:
            return rez