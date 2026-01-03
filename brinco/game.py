from dataclasses import dataclass, field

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

    def advance(self, direction, jump, held, seconds):
        self.elapsed += seconds
        self.player.x = max(0, self.player.x + direction * 210 * seconds)

def new_game(seed):
    return Game(seed)
