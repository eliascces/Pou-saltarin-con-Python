import pygame

from .config import WIDTH, HEIGHT
from .draw import play
from .game import Game


def run():
    pygame.init()
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Brinco Mineral")
        clock = pygame.time.Clock()
        game = Game(1)
        live = True
        while live:
            seconds = clock.tick(60) / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    live = False
            keys = pygame.key.get_pressed()
            direction = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
            game.advance(direction, bool(keys[pygame.K_SPACE]), bool(keys[pygame.K_SPACE]), seconds)
            play(screen, game)
            pygame.display.flip()
    finally:
        pygame.quit()
