import unittest

from brinco.game import new_game


class LifecycleTest(unittest.TestCase):
    def test_restart_is_independent(self):
        first = new_game(15)
        first.player.x = 300
        first.world.platforms.clear()
        first.shards = 3
        second = new_game(15)
        third = new_game(15)
        self.assertEqual(second, third)
        self.assertNotEqual(first.player.x, second.player.x)
        self.assertTrue(second.world.platforms)
        self.assertEqual(second.shards, 0)

    def test_fall_finishes_the_run(self):
        from brinco.config import FALL_LIMIT, STEP
        run = new_game(7)
        run.player.y = FALL_LIMIT + 1
        run.advance(0, False, False, STEP)
        self.assertEqual(run.reason, "fall")

    def test_restart_reframes_from_beginning(self):
        first = new_game(2)
        first.camera = 800
        first.player.x = 1150
        self.assertEqual(new_game(2).camera, 0.0)
