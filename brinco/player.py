from dataclasses import dataclass
from .config import (
    AIR_ACCEL, BODY_HEIGHT, BODY_WIDTH, EDGE_GRACE, FLOOR, GRAVITY, GROUND_BRAKE,
    JUMP_BUFFER, JUMP_CUT, JUMP_SPEED, RUN_ACCEL, RUN_SPEED, START_X, TERMINAL_SPEED,
)


@dataclass
class Player:
    x: float = START_X
    y: float = FLOOR - BODY_HEIGHT
    vx: float = 0.0
    vy: float = 0.0
    grounded: bool = True
    facing: int = 1
    edge_grace: float = EDGE_GRACE
    buffered: float = 0.0
    width: int = BODY_WIDTH
    height: int = BODY_HEIGHT

    def drawing_box(self):
        return round(self.x), round(self.y), self.width, self.height

    def steer(self, direction, seconds, platforms):
        self.facing = direction or self.facing
        target = direction * RUN_SPEED
        difference = target - self.vx
        acceleration = AIR_ACCEL
        if self.grounded:
            acceleration = RUN_ACCEL if direction else GROUND_BRAKE
        limit = acceleration * seconds
        self.vx += max(-limit, min(limit, difference))
        prior = self.x
        self.x = max(0, self.x + self.vx * seconds)
        for tile in platforms:
            if not (self.y < tile.y + tile.height and self.y + self.height > tile.y):
                continue
            if prior + self.width <= tile.x < self.x + self.width:
                self.x, self.vx = tile.x - self.width, 0.0
            elif self.x < tile.right <= prior:
                self.x, self.vx = tile.right, 0.0

    def vertical(self, jump, held, seconds, platforms):
        self.edge_grace = EDGE_GRACE if self.grounded else max(0.0, self.edge_grace - seconds)
        self.buffered = JUMP_BUFFER if jump else max(0.0, self.buffered - seconds)
        if self.buffered > 0 and self.edge_grace > 0:
            self.buffered = 0.0
            self.edge_grace = 0.0
            self.vy = -JUMP_SPEED
            self.grounded = False
        if not held and self.vy < -JUMP_SPEED * JUMP_CUT:
            self.vy = -JUMP_SPEED * JUMP_CUT
        self.vy = min(TERMINAL_SPEED, self.vy + GRAVITY * seconds)
        self.grounded = False
        previous = self.y
        self.y += self.vy * seconds
        if self.vy >= 0:
            contacts = [
                tile for tile in platforms
                if self.x < tile.right and self.x + self.width > tile.x
                and previous + self.height <= tile.y + 1e-6 <= self.y + self.height + 1e-6
            ]
            if contacts:
                self.y = min(tile.y for tile in contacts) - self.height
                self.vy = 0.0
                self.grounded = True

        else:
            ceiling = [
                tile.y + tile.height for tile in platforms
                if self.x < tile.right and self.x + self.width > tile.x
                and self.y <= tile.y + tile.height <= previous
            ]
            if ceiling:
                self.y = max(ceiling)
                self.vy = 0.0
