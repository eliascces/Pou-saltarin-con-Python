from dataclasses import dataclass
from math import sin


@dataclass(frozen=True)
class Crystal:
    x: int
    y: int

def touches(player, x, y, width, height):
    return (player.x < x + width and player.x + player.width > x
            and player.y < y + height and player.y + player.height > y)

@dataclass(frozen=True)
class Hazard:
    anchor: int
    y: int
    kind: str = "spike"
    width: int = 30
    height: int = 24

    def x_at(self, elapsed):
        return self.anchor + sin(elapsed * 1.8 + self.anchor * .013) * 16 if self.kind == "scout" else self.anchor
