from functools import lru_cache
from pathlib import Path

import pygame

ROOT = Path(__file__).resolve().parents[1] / "assets" / "fonts"
INK = "#f8ead6"
MUTED = "#aec3ba"
BACK = "#131d23"
PANEL = "#1c2e34"
LINE = "#536861"
GOLD = "#f2d28b"
TEAL = "#82dad0"
REST = "#243a3e"


@lru_cache(maxsize=24)
def font(size, face="atkinson"):
    return pygame.font.Font(str(ROOT / (face + ".ttf")), size)


def text(surface, message, x, y, size=23, color=INK, face="atkinson"):
    surface.blit(font(size, face).render(message, True, color), (x, y))
