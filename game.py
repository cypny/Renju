import copy

from enums import *




class game:
    def __init__(self, board_size):
        self.board_size = board_size
        self.board = [[Color.EMPTY for y in range(board_size)] for x in range(board_size)]
        self.current_player = Color.BLACK
        self.game_over = False
        self.history = []

    def make_move(self, row, col):
        if self.board[row][col] == Color.EMPTY and not self.game_over:
            board_state = copy.deepcopy(self.board)
            self.history.append((row, col, self.current_player, board_state))
            self.board[row][col] = self.current_player
            if self.check_win():
                self.game_over = True
                return True
            if self.current_player == Color.BLACK:
                self.current_player = Color.WHITE
            else:
                self.current_player = Color.BLACK

            return True
        return False

    def undo_move(self, player_color):
        while self.history:
            row, col, color, board_state = self.history.pop()
            self.board = board_state
            self.current_player = color
            self.game_over = False
            if color == player_color:
                 break
    def calculate_score(self):
        return 220 - len(self.history) / 2


    def check_win(self):
        for x in range(self.board_size):
            for y in range(self.board_size):
                if self.board[x][y] == Color.EMPTY:
                    continue
                color = self.board[x][y]
                for dx in range(-1, 2):
                    for dy in range(-1, 2):
                        count = 1
                        if abs(dx) + abs(dy) > 0:
                            for i in range(1, 5):
                                new_x, new_y = x + dx * i, y + dy * i
                                if not (0 <= new_x < self.board_size and 0 <= new_y < self.board_size):
                                    break
                                if self.board[new_x][new_y] != self.board[x][y]:
                                    break
                                count += 1

                        if count >= 5:
                            return True
        return False