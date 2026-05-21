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

    def test_opening_is_fixed_and_wider_than_late_terrain(self):
        world = World(0)
        world.cover(12000)
        self.assertEqual([(p.x, p.y) for p in world.platforms[:3]], [(0, 515), (475, 487), (825, 507)])
        self.assertGreater(world.platforms[0].width, world.platforms[-1].width)

    def test_late_trims_preserve_adjacent_platforms(self):
        world = World(35)
        for right in range(1000, 150000, 119):
            world.cover(right)
            world.trim(right - 1700)
        self.assertGreaterEqual(world.platforms[-1].right, 149850)
        self.assertLessEqual(len(world.platforms), 10)
        self.assertTrue(all(reachable(a, b) for a,b in zip(world.platforms, world.platforms[1:])))
