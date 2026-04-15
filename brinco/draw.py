import pygame

from .config import WIDTH


def play(surface, game):
    surface.fill("#17292e")
    for platform in game.world.platforms:
        if platform.x < game.camera + WIDTH and platform.right > game.camera:
            pygame.draw.rect(surface, "#47625e", (platform.x - game.camera, platform.y, platform.width, platform.height))
    for crystal in game.world.crystals:
        x, y = round(crystal.x - game.camera), crystal.y
        pygame.draw.polygon(surface, "#f7d368", [(x,y-9),(x+7,y),(x,y+9),(x-7,y)])
    for danger in game.world.hazards:
        x, y = round(danger.x_at(game.elapsed) - game.camera), danger.y
        pygame.draw.rect(surface, "#ec785b", (x, y, danger.width, danger.height))
    p = game.player
    x, y, width, height = p.drawing_box()
    pygame.draw.rect(surface, "#f2d778", (x - round(game.camera), y, width, height))

    distance, shards = game.score
    font = pygame.font.Font(None, 29)
    surface.blit(font.render(f"{distance} m   ·   {shards} fragmentos", True, "#f6ead4"), (25, 20))
