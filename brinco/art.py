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
    pygame.draw.line(surface, "#c2cfad", (x,y+1), (x+width-1,y+1), 3)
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
        pygame.draw.lines(surface, "#ffe0ba", False, teeth[:-1], 2)
        pygame.draw.line(surface, "#6b3437", (x,y+22), (x+30,y+22), 2)

@lru_cache(maxsize=1)
def atmosphere():
    surface = pygame.Surface((WIDTH, HEIGHT)).convert()
    top, bottom = (17, 30, 39), (43, 70, 66)
    for y in range(HEIGHT):
        t = y / HEIGHT
        shade = tuple(round(a + (b-a) * t) for a,b in zip(top,bottom))
        pygame.draw.line(surface, shade, (0,y), (WIDTH,y))
    return surface


def quarry(surface, camera=0, reduced=False, hero=False):
    surface.blit(atmosphere(), (0,0))
    if hero:
        pygame.draw.circle(surface, "#203d43", (755,326), 226)
        pygame.draw.circle(surface, "#28484a", (755,326), 190)
        pygame.draw.arc(surface, "#57736a", (523,94,464,464), .13, 5.97, 1)
        pygame.draw.arc(surface, "#456057", (550,121,410,410), .72, 5.25, 1)
    offset = 0 if reduced else camera
    strata = [
        (380, ".09", "#233d43", 17, [20,64,41,130,54,78,105,53,124,39,109]),
        (441, ".18", "#2b484b", 31, [6,57,112,22,61,135,51,142,36,84,69]),
        (520, ".32", "#345346", 43, [17,99,48,121,63,75,39,92,34,62,27]),
    ]
    for base, ratio, color, seed, heights in strata:
        slide = int(offset * float(ratio)) % 1000
        for repeat in (-1000,0,1000):
            left = repeat - slide
            row = [(left + i * 100, base-h) for i, h in enumerate(heights)]
            pygame.draw.polygon(surface, color, [*row,(left+1000,HEIGHT),(left,HEIGHT)])
            for index, ((x0,y0),(x1,y1)) in enumerate(zip(row,row[1:])):
                if index % 2 == 0:
                    rgb = pygame.Color(color)
                    pale = (rgb.r+4,rgb.g+7,rgb.b+5)
                    pygame.draw.polygon(surface, pale, [(x0,y0),(x1,y1),(x1+48,base+47),(x0+40,base+10)])
    rng = Random(29)
    for _ in range(115):
        x = rng.randrange(WIDTH)
        y = rng.randrange(130, 478)
        pygame.draw.circle(surface, rng.choice(("#54736e","#4e6761","#324d4d")), (x,y), rng.choice((1,1,2)))
    if hero:
        left = pygame.Surface((WIDTH,HEIGHT), pygame.SRCALPHA)
        for x in range(0, 640, 4):
            alpha = round(226 * (1 - (x/640)**2))
            pygame.draw.rect(left, (14,24,29,alpha), (x,0,4,HEIGHT))
        surface.blit(left, (0,0))
        pygame.draw.ellipse(surface, "#16262b", (600,438,307,43))
        pygame.draw.polygon(surface, "#507166", [(585,450),(632,435),(869,435),(920,453),(890,474),(623,474)])
        for x, y, radius in [(579,339,7),(880,203,8),(910,365,6),(702,140,4),(618,407,3)]:
            pygame.draw.polygon(surface, "#9fdac1", [(x,y-radius),(x+radius//2,y),(x,y+radius),(x-radius//2,y)])

def chip(surface, x, y, elapsed, phase, reduced=False):
    drift = 0 if reduced else round(sin(elapsed * 4 + phase) * 2.8)
    y += drift
    pygame.draw.polygon(surface, "#eebc66", [(x,y-10),(x+7,y-2),(x+4,y+7),(x,y+10),(x-7,y+1),(x-4,y-6)])
    pygame.draw.polygon(surface, "#ffe1a3", [(x,y-10),(x+7,y-2),(x,y+1),(x-4,y-6)])
