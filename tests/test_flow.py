import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from brinco.app import App, Screen
from brinco.config import STEP
from brinco.storage import read_record


def key(app, value):
    app.handle(pygame.event.Event(pygame.KEYDOWN, key=value))


class FlowTest(unittest.TestCase):
    def test_can_start_collect_jump_pause_finish_and_restart(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            app = App(path, seed=19)
            key(app, pygame.K_RETURN)
            for _ in range(55):
                app.update(1 / 60, 1)
            self.assertEqual(app.game.shards, 1)
            for _ in range(100):
                if app.game.player.x >= 332:
                    break
                app.update(STEP, 1)
            key(app, pygame.K_SPACE)
            for _ in range(23):
                app.update(1 / 60, 1, True)
            self.assertLess(app.game.player.y, 450)
            app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
            frozen = app.game.player.x, app.game.player.y
            app.update(.07, 1, True)
            self.assertEqual(app.scene, Screen.PAUSE)
            self.assertEqual((app.game.player.x, app.game.player.y), frozen)
            key(app, pygame.K_ESCAPE)
            for _ in range(720):
                if app.scene is Screen.RESULT:
                    break
                app.update(1 / 60, 1)
            self.assertEqual(app.scene, Screen.RESULT)
            self.assertEqual(app.game.reason, "fall")
            self.assertEqual(read_record(path).distance, app.game.distance)
            key(app, pygame.K_r)
            self.assertEqual(app.scene, Screen.PLAY)
            self.assertEqual(app.game.score, (0, 0))

    def test_settings_can_be_changed_without_audio_or_mouse(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.json"
            app = App(path, seed=2)
            key(app, pygame.K_DOWN)
            key(app, pygame.K_RETURN)
            self.assertEqual(app.scene, Screen.SETTINGS)
            key(app, pygame.K_RETURN)
            key(app, pygame.K_DOWN)
            key(app, pygame.K_RIGHT)
            key(app, pygame.K_ESCAPE)
            self.assertEqual(app.scene, Screen.START)
            settings = App(path).settings
            self.assertTrue(settings.reduced)
            self.assertEqual(settings.volume, 70)
