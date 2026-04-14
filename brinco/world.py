from dataclasses import dataclass, field
from math import sqrt
from random import Random

from .config import FLOOR, GRAVITY, JUMP_SPEED, RUN_SPEED
from .entities import Crystal, Hazard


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
    seed: int = 0
    index: int = 0
    random: Random = field(init=False, compare=False, repr=False)
    platforms: list[Platform] = field(default_factory=lambda: [
        Platform(0, FLOOR, 395),
        Platform(475, FLOOR - 28, 256),
        Platform(825, FLOOR - 8, 250),
    ])
    crystals: list[Crystal] = field(default_factory=lambda: [
        Crystal(223, FLOOR - 25), Crystal(546, FLOOR - 54), Crystal(593, FLOOR - 54),
        Crystal(914, FLOOR - 34),
    ])
    hazards: list[Hazard] = field(default_factory=list)

    def __post_init__(self):
        self.random = Random(self.seed)

    def append_one(self):
        patterns = (BEGINNER, INTERMEDIATE, ADVANCED)[difficulty(self.index)]
        origin = self.platforms[-1]
        candidates = [tile for part in patterns if reachable(origin, tile := part.after(origin))]
        target = self.random.choice(candidates) if candidates else Span(79, 0, 264).after(origin)
        self.platforms.append(target)
        for offset in (63, 91, 119):
            self.crystals.append(Crystal(target.x + offset, target.y - 25))
        if self.index >= 4 and self.index % 3 != 0 and target.width >= 210:
            kind = "scout" if self.index >= 8 and self.index % 2 else "spike"
            self.hazards.append(Hazard(target.x + target.width - 81, target.y - 24, kind))
        self.index += 1
        return True

    def trim(self, left):
        self.platforms = [tile for tile in self.platforms if tile.right >= left]
        self.crystals = [item for item in self.crystals if item.x >= left]
        self.hazards = [item for item in self.hazards if item.anchor + item.width >= left]

    def cover(self, right):
        while self.platforms[-1].right < right and self.append_one():
            pass

@dataclass(frozen=True)
class Span:
    gap: int
    rise: int
    width: int

    def after(self, tile):
        return Platform(tile.right + self.gap, max(325, min(530, tile.y - self.rise)), self.width)

def landing_reach(rise):
    discriminant = JUMP_SPEED ** 2 - 2 * GRAVITY * rise
    if discriminant < 0:
        return 0.0
    return RUN_SPEED * (JUMP_SPEED + sqrt(discriminant)) / GRAVITY

def reachable(origin, destination):
    gap = destination.x - origin.right
    rise = origin.y - destination.y
    return 58 <= gap <= landing_reach(rise) - 31 and destination.width >= 140

def difficulty(index):
    if index < 5:
        return 0
    if index < 15:
        return 1
    return 2

BEGINNER = (
    Span(87, -21, 266), Span(98, 17, 247), Span(95, 35, 285),
    Span(82, -34, 250),
)

INTERMEDIATE = (
    Span(108, 42, 235), Span(128, -44, 222), Span(110, 60, 230),
    Span(117, -23, 240), Span(98, 20, 215),
)

ADVANCED = (
    Span(135, -42, 205), Span(108, 63, 205), Span(133, 12, 215),
    Span(119, -62, 230), Span(116, 41, 202),
)
