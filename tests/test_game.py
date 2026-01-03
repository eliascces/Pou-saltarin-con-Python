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
