import pygame

from .config import HEIGHT, WIDTH
from .theme import BACK, GOLD, INK, LINE, MUTED, PANEL, REST, TEAL, text


def start_view(surface, game, options):
    surface.fill(BACK)
    text(surface, "BRINCO", 66, 86, 103, INK, "barlow")
    text(surface, "MINERAL", 63, 174, 114, GOLD, "barlow")
    text(surface, "Salta por la cantera y recoge fragmentos.", 72, 316, 23, MUTED)
