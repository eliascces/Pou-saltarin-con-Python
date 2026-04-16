from enum import Enum

import pygame

from .config import HEIGHT, MAX_FRAME, STEP, WIDTH
from .draw import play
from .game import END_LABELS, new_game
from .storage import data_path, update_record


class Screen(Enum):
    START = "inicio"
    PLAY = "partida"
    PAUSE = "pausa"
    RESULT = "resultados"


def run():
    pygame.init()
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Brinco Mineral")
        clock = pygame.time.Clock()
        game = new_game(1)
        scene = Screen.START
        live = True
        remainder = 0.0
        queued_jump = False
        while live:
            seconds = min(clock.tick(60) / 1000, MAX_FRAME)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    live = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    if scene in (Screen.START, Screen.RESULT):
                        game = new_game(1)
                        scene = Screen.PLAY
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and scene is Screen.PLAY:
                    queued_jump = True
            keys = pygame.key.get_pressed()
            direction = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
            if scene is Screen.PLAY:
                remainder += seconds
                while remainder >= STEP:
                    game.advance(direction, queued_jump, bool(keys[pygame.K_SPACE]), STEP)
                    queued_jump = False
                    remainder -= STEP
                    if game.reason:
                        scene = Screen.RESULT
                        update_record(data_path(), game.score)
                        remainder = 0.0
                        break
            play(screen, game)
            if scene is Screen.START:
                font = pygame.font.Font(None, 42)
                screen.blit(font.render("Brinco Mineral · Enter para jugar", True, "#f6ead4"), (48, 64))
            if scene is Screen.RESULT:
                font = pygame.font.Font(None, 42)
                screen.blit(font.render(END_LABELS[game.reason], True, "#f6ead4"), (48, 62))
            pygame.display.flip()
    finally:
        pygame.quit()
