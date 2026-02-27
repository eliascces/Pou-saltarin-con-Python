from dataclasses import dataclass, field

from .config import FLOOR


@dataclass(frozen=True)
class Platform:
    x: int
    y: int
    width: int
    height: int = 105

    @property
    def right(self):
        return self.x + self.width


@dataclass
class World:
    platforms: list[Platform] = field(default_factory=lambda: [
        Platform(0, FLOOR, 395),
        Platform(475, FLOOR - 28, 256),
        Platform(825, FLOOR - 8, 250),
    ])
    crystals: list = field(default_factory=list)
    hazards: list = field(default_factory=list)

@dataclass(frozen=True)
class Span:
    gap: int
    rise: int
    width: int

    def after(self, tile):
        return Platform(tile.right + self.gap, max(325, min(530, tile.y - self.rise)), self.width)
