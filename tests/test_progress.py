from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from brinco.camera import follow
from brinco.storage import Record, read_record, update_record
from brinco.world import World


class ProgressTest(unittest.TestCase):
    def test_best_is_persisted_and_recovers(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "record.json"
            self.assertEqual(read_record(path), Record())
            path.write_text("{mal", encoding="utf-8")
            self.assertEqual(update_record(path, (185, 4)), (Record(185, 4), True))
            self.assertEqual(update_record(path, (182, 9)), (Record(185, 4), False))
            self.assertEqual(read_record(path), Record(185, 4))

    def test_camera_is_smooth_and_world_is_bounded(self):
        self.assertGreater(follow(0, 200, .12), 0)
        self.assertLess(follow(0, 200, .12), 200)
        world = World(5)
        for x in range(0, 250000, 80):
            world.cover(x + 1400)
            world.trim(x - 750)
        self.assertLess(len(world.platforms), 15)
        self.assertLess(len(world.crystals), 50)
        self.assertLess(len(world.hazards), 15)

    def test_preferences_and_record_share_storage(self):
        from brinco.settings import Settings, read_settings, save_settings
        with TemporaryDirectory() as folder:
            path = Path(folder) / "record.json"
            save_settings(path, Settings(True, 40, True))
            update_record(path, (80, 8))
            self.assertEqual(read_settings(path), Settings(True, 40, True))
            self.assertEqual(read_record(path), Record(80, 8))

    def test_inaccessible_or_incomplete_data(self):
        from brinco.settings import Settings, read_settings
        with TemporaryDirectory() as folder:
            path = Path(folder) / "record.json"
            path.write_text('{"distance": 15}', encoding="utf-8")
            self.assertEqual(read_record(path), Record(15))
            self.assertEqual(read_settings(path), Settings())
            path.write_text('{"distance": true, "shards": -1}', encoding="utf-8")
            self.assertEqual(read_record(path), Record())
            impossible = path / "child.json"
            self.assertEqual(read_record(impossible), Record())
            self.assertEqual(update_record(impossible, (1, 0)), (Record(1, 0), True))
