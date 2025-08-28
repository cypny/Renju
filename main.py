import sys
import pygame
import hard_bot
import easy_bot
import game
from enums import *

pygame.init()

window_size = 800
global board_size
board_size = 15
cell_size = window_size // (board_size + 1)
black = (0, 0, 0)
white = (255, 255, 255)
brown = (139, 69, 19)
gray = (128, 128, 128)

screen = pygame.display.set_mode((window_size, window_size))
pygame.display.set_caption('Рэндзю')


class Button:
    def __init__(self, x, y, width, height, text, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.font = pygame.font.Font(None, 36)

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)
        text_surface = self.font.render(self.text, True, black)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


class Menu:
    def __init__(self):
        btn_width = 300
        btn_height = 50
        center_x = window_size // 2 - btn_width // 2

        self.pvp_btn = Button(center_x, 200, btn_width, btn_height, "Игра против друга", white)
        self.bot_btn = Button(center_x, 300, btn_width, btn_height, "Игра против бота", white)

        self.easy_btn = Button(center_x, 200, btn_width, btn_height, "Легкий", white)
        self.hard_btn = Button(center_x, 300, btn_width, btn_height, "Сложный", white)

        self.black_btn = Button(center_x, 200, btn_width, btn_height, "Играть черными", white)
        self.white_btn = Button(center_x, 300, btn_width, btn_height, "Играть белыми", white)
        self.undo_button = Button(window_size - 150, 10, 140, 40, "Назад", white)

        self.state = "main"
        self.difficulty = None
        self.player_color = None
        self.game_mode = None

    def draw(self):
        screen.fill(brown)
        font = pygame.font.Font(None, 48)

        if self.state == "main":
            title = font.render("Выберите режим игры", True, white)
            screen.blit(title, (window_size // 2 - title.get_width() // 2, 100))
            self.pvp_btn.draw()
            self.bot_btn.draw()

        elif self.state == "difficulty":
            title = font.render("Выберите сложность", True, white)
            screen.blit(title, (window_size // 2 - title.get_width() // 2, 100))
            self.easy_btn.draw()
            self.hard_btn.draw()

        elif self.state == "color":
            title = font.render("Выберите цвет", True, white)
            screen.blit(title, (window_size // 2 - title.get_width() // 2, 100))
            self.black_btn.draw()
            self.white_btn.draw()

    def handle_click(self, pos):
        if self.state == "main":
            if self.pvp_btn.is_clicked(pos):
                self.game_mode = "pvp"
                return True
            elif self.bot_btn.is_clicked(pos):
                self.game_mode = "bot"
                self.state = "difficulty"

        elif self.state == "difficulty":
            if self.easy_btn.is_clicked(pos):
                self.difficulty = "easy"
                self.state = "color"
            elif self.hard_btn.is_clicked(pos):
                self.difficulty = "hard"
                self.state = "color"

        elif self.state == "color":
            if self.black_btn.is_clicked(pos):
                self.player_color = Color.BLACK
                return True
            elif self.white_btn.is_clicked(pos):
                self.player_color = Color.WHITE
                return True
        return False


def draw_board():
    screen.fill(brown)
    # Рисуем линии доски
    for i in range(board_size):
        # Вертикальные линии
        pygame.draw.line(screen, black,
                         (cell_size * (i + 1), cell_size),
                         (cell_size * (i + 1), window_size - cell_size))
        # Горизонтальные линии
        pygame.draw.line(screen, black,
                         (cell_size, cell_size * (i + 1)),
                         (window_size - cell_size, cell_size * (i + 1)))


def draw_stones(game):
    for row in range(board_size):
        for col in range(board_size):
            if game.board[row][col] != Color.EMPTY:
                if game.board[row][col] == Color.BLACK:
                    color = black
                else:
                    color = white
                center = (cell_size * (col + 1), cell_size * (row + 1))
                pygame.draw.circle(screen, color, center, cell_size // 2 - 2)


def draw_winner_text(winner):
    font = pygame.font.Font(None, 74)
    if winner == Color.BLACK:
        text = "Черные победили!"
    else:
        text = "Белые победили!"
    text_surface = font.render(text, True, white)
    text_rect = text_surface.get_rect(center=(window_size // 2, window_size // 2))

    s = pygame.Surface((window_size, 100))
    s.set_alpha(128)
    s.fill(black)
    screen.blit(s, (0, window_size // 2 - 50))

    screen.blit(text_surface, text_rect)
def draw_score_text(score):
    font = pygame.font.Font(None, 40)
    text = f"Счет: {score}"
    text_surface = font.render(text, True, white)
    text_rect = text_surface.get_rect(center=(window_size // 2, window_size // 2 + 50))
    screen.blit(text_surface, text_rect)


def main():
    menu = Menu()
    game_board = None
    bot = None
    undo_pressed = False

    while True:
        if game_board is None:
            menu.draw()
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if menu.handle_click(event.pos):
                        game_board = game.game(board_size)
                        if menu.game_mode == "bot":
                            color_bot = Color.BLACK
                            if menu.player_color == Color.BLACK:
                                color_bot = Color.WHITE
                            if menu.difficulty == "easy":
                                bot = easy_bot.easy_bot(color_bot, board_size)
                            else:
                                bot = hard_bot.hard_bot(color_bot, board_size)
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN and not game_board.game_over:
                    if menu.undo_button.is_clicked(event.pos):
                        if len(game_board.history) > 0:
                            game_board.undo_move(menu.player_color)
                            undo_pressed = True
                            continue

                    if menu.game_mode == "bot" and game_board.current_player != menu.player_color:
                         continue
                    x, y = event.pos
                    col = round((x - cell_size) / cell_size)
                    row = round((y - cell_size) / cell_size)

                    if 0 <= row < board_size and 0 <= col < board_size:
                        if game_board.make_move(row, col):
                            if game_board.game_over:
                                winner = game_board.current_player
                            undo_pressed = False


            if (bot and not game_board.game_over and
                    game_board.current_player != menu.player_color and not undo_pressed):
                game_board = bot.make_move(game_board)


            draw_board()
            draw_stones(game_board)
            menu.undo_button.draw()
            if game_board.game_over:
                draw_winner_text(game_board.current_player)
                score = game_board.calculate_score()
                draw_score_text(score)

            pygame.display.flip()


if __name__ == "__main__":
    main()