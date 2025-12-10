from dataclasses import dataclass, field

from .config import FLOOR, START_X, BODY_HEIGHT


@dataclass
class Game:
    seed: int
    x: float = START_X
    y: float = FLOOR - BODY_HEIGHT
    distance: int = 0
    shards: int = 0
    camera: float = 0.0
    reason: str | None = None
    elapsed: float = 0.0
