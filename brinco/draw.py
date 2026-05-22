import pygame

from .art import chip, danger_shape, quarry, rock_platform, running_geode
from .config import WIDTH
from .theme import GOLD, INK, MUTED, TEAL, text


def play(surface, game, reduced=False):
    quarry(surface, game.camera, reduced)
    for platform in game.world.platforms:
        if platform.x < game.camera + WIDTH and platform.right > game.camera:
            rock_platform(surface, round(platform.x - game.camera), platform.y, platform.width, platform.height, platform.x)
    for crystal in game.world.crystals:
        x, y = round(crystal.x - game.camera), crystal.y
        chip(surface, x, y, game.elapsed, crystal.x * .016, reduced)
    for danger in game.world.hazards:
        x, y = round(danger.x_at(game.elapsed) - game.camera), danger.y
        danger_shape(surface, danger, x, y)
    p = game.player
    x, y, width, height = p.drawing_box()
    running_geode(surface, x - round(game.camera), y, width, height, p, game.elapsed, reduced)

    hud(surface, game)


def hud(surface, game):
    distance, shards = game.score
    text(surface, "DISTANCIA", 30, 21, 15, MUTED)
    text(surface, f"{distance} m", 29, 37, 37, INK, "barlow")
    text(surface, "FRAGMENTOS", WIDTH - 167, 21, 15, MUTED)
    text(surface, str(shards), WIDTH - 167, 37, 37, TEAL, "barlow")
    pygame.draw.line(surface, "#658181", (29, 87), (WIDTH - 29, 87))
    text(surface, "Esc  Pausa", WIDTH - 167, 94, 18, MUTED)
    if game.distance < 50 and game.elapsed < 10:
        text(surface, "Flechas o A/D para moverte    Espacio para saltar", 30, 99, 18, MUTED)
    if game.shards and 0 <= game.elapsed - game.collected_at < .55:
        text(surface, "+1", WIDTH - 87, 43, 22, GOLD, "barlow")
