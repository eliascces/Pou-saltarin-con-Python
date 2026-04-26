import pygame

from .config import HEIGHT, WIDTH
from .theme import BACK, GOLD, INK, LINE, MUTED, PANEL, REST, TEAL, text


def start_view(surface, game, options, focus):
    surface.fill(BACK)
    text(surface, "BRINCO", 66, 86, 103, INK, "barlow")
    text(surface, "MINERAL", 63, 174, 114, GOLD, "barlow")
    text(surface, "Salta por la cantera y recoge fragmentos.", 72, 316, 23, MUTED)

    buttons(surface, options, focus, 72, 380)
    keys_help(surface)


def buttons(surface, labels, focus, x, y, width=250):
    for index, label in enumerate(labels):
        box = pygame.Rect(x, y + 51 * index, width, 45)
        active = index == focus
        pygame.draw.rect(surface, GOLD if active else REST, box, border_radius=8)
        pygame.draw.rect(surface, pygame.Color(GOLD if active else LINE), box, width=1, border_radius=8)
        text(surface, label, box.x + 16, box.y + 10, 23, BACK if active else INK)
        if active:
            edge = box.right - 16
            cy = box.centery
            pygame.draw.lines(surface, BACK, False, [(edge-6, cy-5), (edge-1, cy), (edge-6, cy+5)], 2)

def keys_help(surface, y=541):
    text(surface, "Mover  ←  →    /    Saltar  Espacio    /    Pausa  Esc", 72, y, 19, MUTED)

def shade(surface):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((12, 22, 25, 200))
    surface.blit(overlay, (0, 0))


def pause_view(surface, options, focus):
    shade(surface)
    text(surface, "Pausa", 364, 161, 84, INK, "barlow")
    text(surface, "Tu posición queda guardada en esta partida.", 366, 257, 20, MUTED)
    buttons(surface, options, focus, 366, 323)
