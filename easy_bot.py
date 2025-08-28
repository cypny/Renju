import random
from enums import *

class easy_bot:
    def __init__(self, color, board_size):
        self.board_size = board_size
        self.board = [[Color.EMPTY for _ in range(board_size)] for _ in range(board_size)]
        self.color = color
        if color == Color.WHITE:
            self.color_player = Color.BLACK
        else:
            self.color_player = Color.WHITE

    def make_move(self, game):
        self.board = game.board
        win_move_player = self.find_win_move(self.color_player)
        if not (win_move_player is None):
            game.make_move(win_move_player[0], win_move_player[1])
            return game
        win_move_bot = self.find_win_move(self.color)
        if not (win_move_bot is None):
            game.make_move(win_move_bot[0], win_move_bot[1])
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

    def find_win_move(self, color):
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
                        if abs(dx) + abs(dy) > 0:
                            for i in range(1, 5):
                                new_x, new_y = x + dx * i, y + dy * i
                                if not (0 <= new_x < self.board_size and 0 <= new_y < self.board_size):
                                    break
                                if self.board[new_x][new_y] == reverse_сolor:
                                    break
                                if self.board[new_x][new_y] == color:
                                    count += 1
                            if count >= 3:
                                new_x, new_y = x + dx * count, y + dy * count
                                if not (0 <= new_x < self.board_size and 0 <= new_y < self.board_size):
                                    continue
                                if (self.board[new_x][new_y] != Color.EMPTY):
                                    continue
                                return (new_x, new_y)