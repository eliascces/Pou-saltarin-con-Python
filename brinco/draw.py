import pygame

from .config import WIDTH


def play(surface, game):
    surface.fill("#17292e")
    for platform in game.world.platforms:
        if platform.x < game.camera + WIDTH and platform.right > game.camera:
            pygame.draw.rect(surface, "#47625e", (platform.x - game.camera, platform.y, platform.width, platform.height))
    p = game.player
    x, y, width, height = p.drawing_box()
    pygame.draw.rect(surface, "#f2d778", (x - round(game.camera), y, width, height))
