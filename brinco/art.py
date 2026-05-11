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

def rock_platform(surface, x, y, width, height, seed):
    # The continuous top edge marks the collision surface.
    outline = [(x,y),(x+width,y),(x+width,y+height-16),(x+width-12,y+height),
               (x+21,y+height+14),(x,y+height-5)]
    pygame.draw.polygon(surface, "#273a42", outline)
    rng = Random(seed * 77)
    scales = ("#2c4449", "#344d50", "#40585a", "#31454c")
    for offset in range(0, width, 36):
        end = min(width, offset + rng.randint(29,54))
        sx, ex = x + offset, x + end
        if sx > WIDTH or ex < 0:
            continue
        dip = rng.randint(32,79)
        pygame.draw.polygon(surface, rng.choice(scales), [(sx,y+8),(ex,y+7),(ex-8,y+dip),(sx+6,y+height-12)])
        pygame.draw.line(surface, "#526966", (sx+5,y+15), (ex-4,y+18), 2)
    pygame.draw.line(surface, "#a5b9a1", (x,y+1), (x+width-1,y+1), 3)
    pygame.draw.line(surface, "#6b8a78", (x,y+5), (x+width-1,y+5), 2)


def danger_shape(surface, danger, x, y):
    if danger.kind == "scout":
        points = [(x,y+11),(x+7,y),(x+23,y),(x+30,y+11),(x+23,y+24),(x+7,y+24)]
        pygame.draw.polygon(surface, "#ed896d", points)
        pygame.draw.polygon(surface, "#824a44", [(x+2,y+12),(x+28,y+12),(x+22,y+22),(x+8,y+22)])
        pygame.draw.line(surface, "#fee1b1", (x+10,y+10),(x+20,y+10), 2)
    else:
        teeth = [(x,y+24),(x+6,y+4),(x+12,y+15),(x+18,y),(x+23,y+15),(x+28,y+6),(x+30,y+24)]
        pygame.draw.polygon(surface, "#ed896d", teeth)
        pygame.draw.lines(surface, "#ffd3a2", False, teeth[:-1], 2)
