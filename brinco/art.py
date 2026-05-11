from functools import lru_cache
from math import sin
from random import Random

import pygame

from .config import HEIGHT, WIDTH


def geode(surface, x, y, width, height, facing=1):
    def plane(points, color):
        pygame.draw.polygon(surface, color, [(round(x + u * width), round(y + v * height)) for u, v in points])

    outer = [(.01,.47),(.17,.15),(.47,.01),(.77,.11),(.97,.39),(.94,.74),(.72,.94),(.29,.99),(.08,.79)]
    plane(outer, "#95ddc7")
    plane([(.045,.45),(.20,.175),(.47,.05),(.74,.15),(.925,.40),(.90,.72),(.70,.90),(.30,.945),(.12,.76)], "#305356")
    plane([(.20,.175),(.47,.05),(.41,.33),(.12,.53),(.045,.45)], "#619183")
    plane([(.47,.05),(.74,.15),(.925,.40),(.69,.39),(.41,.33)], "#437972")
    plane([(.30,.945),(.37,.72),(.64,.65),(.90,.72),(.70,.90)], "#223c44")
    plane([(.29,.44),(.44,.30),(.62,.29),(.78,.46),(.68,.68),(.47,.75),(.32,.62)], "#29494d")
    plane([(.34,.46),(.47,.34),(.61,.335),(.73,.47),(.64,.62),(.48,.69),(.37,.59)], "#71d5ba")
    plane([(.47,.34),(.61,.335),(.73,.47),(.55,.52),(.34,.46)], "#b4efd5")
    plane([(.55,.52),(.73,.47),(.64,.62),(.48,.69)], "#4faa9f")
    plane([(.34,.46),(.55,.52),(.48,.69),(.37,.59)], "#83e0be")
    plane([(.12,.69),(.32,.62),(.37,.72),(.30,.945),(.12,.76)], "#3c6666")
    eye_x = .543 if facing > 0 else .474
    radius = max(1, round(width * .035))
    for offset in (-.065,.075):
        pygame.draw.circle(surface, "#193738", (round(x + (eye_x + offset) * width), round(y + .505 * height)), radius)

def running_geode(surface, x, y, width, height, player, elapsed, reduced=False):
    squash = 0.0
    if not reduced:
        if player.grounded:
            squash = .055 * abs(sin(elapsed * 16)) if abs(player.vx) > 20 else .018
        elif player.vy < 0:
            squash = -.13
        elif player.vy > 320:
            squash = -.07
    display_width = width * (1 + squash)
    display_height = height * (1 - squash)
    geode(surface, x + (width-display_width)/2, y + height-display_height,
          display_width, display_height, player.facing)
