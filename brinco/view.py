import pygame

from .art import geode, quarry
from .config import HEIGHT, WIDTH
from .theme import BACK, GOLD, INK, LINE, MUTED, PANEL, REST, TEAL, text


def start_view(surface, game, options, focus):
    quarry(surface, hero=True)
    geode(surface, 622, 171, 252, 270)
    text(surface, "BRINCO", 66, 86, 103, INK, "barlow")
    text(surface, "MINERAL", 63, 174, 114, GOLD, "barlow")
    text(surface, "Cruza la cantera y reúne sus fragmentos.", 72, 312, 23, MUTED)

    buttons(surface, options, focus, 72, 365)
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
    text(surface, "Mover  Flechas o A/D    /    Saltar  Espacio    /    Pausa  Esc", 72, y, 19, MUTED)

def shade(surface):
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((12, 22, 25, 200))
    surface.blit(overlay, (0, 0))


def pause_view(surface, options, focus):
    shade(surface)
    text(surface, "Pausa", 364, 161, 84, INK, "barlow")
    text(surface, "Tu posición se conserva en esta partida.", 366, 257, 20, MUTED)
    buttons(surface, options, focus, 366, 323)

def result_view(surface, game, record, new_record, options, focus):
    from .game import END_LABELS

    shade(surface)
    text(surface, "Fin del recorrido", 294, 104, 75, INK, "barlow")
    text(surface, END_LABELS.get(game.reason, ""), 302, 205, 24, MUTED)
    text(surface, f"{game.distance} m", 302, 235, 61, GOLD, "barlow")
    text(surface, f"{game.shards} fragmentos", 508, 250, 28, TEAL)
    text(surface, "Nuevo récord" if new_record else f"Récord personal  {record.distance} m", 304, 304, 21, INK)
    buttons(surface, options, focus, 302, 365)
    text(surface, "R  Reintentar", 304, 488, 18, MUTED)

def viewport(size):
    scale = min(size[0] / WIDTH, size[1] / HEIGHT)
    width, height = max(1, round(WIDTH * scale)), max(1, round(HEIGHT * scale))
    return pygame.Rect((size[0] - width) // 2, (size[1] - height) // 2, width, height)

def settings_view(surface, options, focus):
    quarry(surface, hero=True, reduced=True)
    text(surface, "Ajustes", 71, 105, 90, INK, "barlow")
    text(surface, "Adapta el movimiento y el sonido.", 74, 231, 24, MUTED)
    buttons(surface, options, focus, 74, 291, 332)
    text(surface, "Flechas izquierda y derecha ajustan el volumen.", 74, 523, 18, MUTED)
