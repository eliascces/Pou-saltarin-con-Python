import unittest

from brinco.world import Platform, World, reachable


class WorldTest(unittest.TestCase):
    def test_seed_keeps_layout_reproducible(self):
        first, second = World(4), World(4)
        first.cover(10000)
        second.cover(10000)
        self.assertEqual(first.platforms, second.platforms)

    def test_every_neighbor_is_reachable(self):
        for seed in range(32):
            world = World(seed)
            world.cover(12500)
            with self.subTest(seed=seed):
                for previous, following in zip(world.platforms, world.platforms[1:]):
                    self.assertTrue(reachable(previous, following), (previous, following))

    def test_rejects_impossible_rise(self):
        self.assertFalse(reachable(Platform(0, 520, 300), Platform(396, 365, 250)))
