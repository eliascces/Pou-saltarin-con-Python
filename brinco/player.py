from dataclasses import dataclass
from .config import BODY_HEIGHT, BODY_WIDTH, FLOOR, START_X


@dataclass
class Player:
    x: float = START_X
    y: float = FLOOR - BODY_HEIGHT
    vx: float = 0.0
    vy: float = 0.0
    grounded: bool = True
    facing: int = 1
    width: int = BODY_WIDTH
    height: int = BODY_HEIGHT
