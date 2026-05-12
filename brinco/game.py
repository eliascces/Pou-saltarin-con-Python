from dataclasses import dataclass, field

from .camera import follow, framing
from .config import BACKTRACK, FALL_LIMIT, START_X, WIDTH
from .entities import touches
from .player import Player
from .world import World


@dataclass
class Game:
    seed: int
    player: Player = field(default_factory=Player)
    world: World = field(default_factory=World)
    distance: int = 0
    shards: int = 0
    camera: float = 0.0
    reason: str | None = None
    elapsed: float = 0.0
    furthest: float = 0.0
    collected_at: float = -1.0

    @property
    def score(self):
        return self.distance, self.shards

    def advance(self, direction, jump, held, seconds):
        if self.reason:
            return
        self.elapsed += seconds
        self.world.cover(max(self.camera, self.player.x) + WIDTH + 240)
        self.player.steer(direction, seconds, self.world.platforms)
        self.furthest = max(self.furthest, self.player.x)
        self.distance = max(0, int((self.furthest - START_X) / 10))
        self.player.x = max(self.player.x, self.furthest - BACKTRACK)
        self.world.trim(self.furthest - BACKTRACK - 250)
        self.player.vertical(jump, held, seconds, self.world.platforms)
        self.camera = follow(self.camera, framing(self.player), seconds)
        remaining = []
        for crystal in self.world.crystals:
            if touches(self.player, crystal.x - 8, crystal.y - 10, 16, 20):
                self.shards += 1
                self.collected_at = self.elapsed
            else:
                remaining.append(crystal)
        self.world.crystals = remaining
        if any(touches(self.player, danger.x_at(self.elapsed), danger.y, danger.width, danger.height)
               for danger in self.world.hazards):
            self.reason = "hazard"
        elif self.player.y > FALL_LIMIT:
            self.reason = "fall"

def new_game(seed):
    return Game(seed, world=World(seed))

END_LABELS = {
    "fall": "Caíste fuera del sendero.",
    "hazard": "Tropezaste con un peligro.",
}
