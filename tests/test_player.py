import unittest

from brinco.config import STEP
from brinco.player import Player
from brinco.world import Platform


class CollisionTest(unittest.TestCase):
    def test_tracks_crossing_of_top(self):
        tile = Platform(0, 140, 220)
        p = Player(x=40, y=20, vy=800, grounded=False)
        p.vertical(False, False, .13, [tile])
        self.assertEqual(p.y + p.height, tile.y)
        self.assertTrue(p.grounded)

    def test_side_is_not_ground(self):
        p = Player(x=50, y=155, vx=300, grounded=False)
        p.steer(1, .15, [Platform(100, 140, 80)])
        self.assertEqual(p.x + p.width, 100)
        self.assertFalse(p.grounded)

    def test_ceiling_stops_ascent(self):
        p = Player(x=30, y=247, vy=-540, grounded=False)
        p.vertical(False, True, STEP, [Platform(0, 140, 200)])
        self.assertEqual(p.y, 245)
        self.assertEqual(p.vy, 0)

    def test_a_released_jump_is_shorter(self):
        def rise(hold):
            p = Player()
            start = p.y
            p.vertical(True, True, STEP, [])
            lower = p.y
            for _ in range(60):
                p.vertical(False, hold, STEP, [])
                lower = min(lower, p.y)
            return start - lower
        self.assertGreater(rise(True), rise(False) + 45)
