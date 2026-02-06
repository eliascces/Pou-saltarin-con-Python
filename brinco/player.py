from dataclasses import dataclass
from .config import BODY_HEIGHT, BODY_WIDTH, FLOOR, RUN_ACCEL, RUN_SPEED, START_X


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

    def drawing_box(self):
        return round(self.x), round(self.y), self.width, self.height

    def steer(self, direction, seconds):
        self.facing = direction or self.facing
        target = direction * RUN_SPEED
        difference = target - self.vx
        limit = RUN_ACCEL * seconds
        self.vx += max(-limit, min(limit, difference))
        self.x = max(0, self.x + self.vx * seconds)
