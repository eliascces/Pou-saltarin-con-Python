from enum import Enum
from random import SystemRandom

import pygame

from .config import HEIGHT, MAX_FRAME, STEP, WIDTH
from .draw import play
from .game import END_LABELS, new_game
from .settings import read_settings, save_settings
from .sound import RATE, Sound
from .storage import data_path, read_record, update_record
from .view import pause_view, result_view, settings_view, start_view, viewport


class Screen(Enum):
    START = "inicio"
    PLAY = "partida"
    PAUSE = "pausa"
    RESULT = "resultados"
    SETTINGS = "ajustes"


class App:
    def __init__(self, progress=None, seed=None):
        self.progress = progress if progress is not None else data_path()
        self.rng = SystemRandom()
        self.seed = seed
        self.settings = read_settings(self.progress)
        self.sound = Sound()
        self.return_to = Screen.START
        self.game = new_game(0)
        self.scene = Screen.START
        self.running = True
        self.focus = 0
        self.queued_jump = False
        self.remainder = 0.0
        self.record = read_record(self.progress)
        self.new_record = False

    def show(self, scene):
        self.scene = scene
        self.focus = 0
        self.remainder = 0.0
        self.queued_jump = False

    def start(self):
        self.game = new_game(self.seed if self.seed is not None else self.rng.getrandbits(32))
        self.new_record = False
        self.show(Screen.PLAY)

    def menu(self):
        if self.scene is Screen.START:
            return ("Jugar", "Ajustes", "Salir")
        if self.scene is Screen.PAUSE:
            return ("Reanudar", "Ajustes", "Volver al inicio")
        if self.scene is Screen.RESULT:
            return ("Reintentar", "Volver al inicio")
        if self.scene is Screen.SETTINGS:
            return (self.motion_label(), self.volume_label(), self.mute_label(), "Volver")
        return ()

    def motion_label(self):
        return "Movimiento reducido  " + ("Sí" if self.settings.reduced else "No")

    def volume_label(self):
        return f"Volumen  {self.settings.volume}%"

    def mute_label(self):
        return "Silencio  " + ("Sí" if self.settings.muted else "No")

    def volume_by(self, delta):
        self.settings.volume = max(0, min(100, self.settings.volume + delta))
        save_settings(self.progress, self.settings)
        self.sound.play("chip", self.settings)

    def activate(self, action):
        if action == "Ajustes":
            self.return_to = self.scene
            self.show(Screen.SETTINGS)
            return
        if action == "Volver":
            self.show(self.return_to)
            return
        if action == self.motion_label():
            self.settings.reduced = not self.settings.reduced
            save_settings(self.progress, self.settings)
            return
        if action == self.volume_label():
            self.volume_by(10 if self.settings.volume < 100 else -100)
            return
        if action == self.mute_label():
            self.settings.muted = not self.settings.muted
            save_settings(self.progress, self.settings)
            return
        if action in ("Jugar", "Reintentar"):
            self.start()
        elif action == "Reanudar":
            self.show(Screen.PLAY)
        elif action == "Volver al inicio":
            self.show(Screen.START)
        elif action == "Salir":
            self.running = False

    def menu_origin(self):
        return {
            Screen.START: (72,365,250), Screen.PAUSE: (366,323,250),
            Screen.RESULT: (302,365,250), Screen.SETTINGS: (74,291,332),
        }.get(self.scene)

    def pointer(self, point, window_size, activate=False):
        options = self.menu()
        if not options:
            return
        area = viewport(window_size)
        if not area.collidepoint(point):
            return
        x0, y0, width = self.menu_origin()
        x = (point[0]-area.x) * WIDTH / area.width
        y = (point[1]-area.y) * HEIGHT / area.height
        for index, label in enumerate(options):
            if x0 <= x < x0 + width and y0 + 51*index <= y < y0 + 51*index + 45:
                self.focus = index
                if activate:
                    self.activate(label)
                return

    def handle(self, event, size=(WIDTH, HEIGHT)):
        if event.type == pygame.MOUSEMOTION:
            self.pointer(event.pos, size)
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.pointer(event.pos, size, activate=True)
        if event.type == pygame.QUIT:
            self.running = False
        if event.type == pygame.WINDOWFOCUSLOST and self.scene is Screen.PLAY:
            self.show(Screen.PAUSE)
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE and self.scene in (Screen.PLAY, Screen.PAUSE):
            self.show(Screen.PAUSE if self.scene is Screen.PLAY else Screen.PLAY)
            return
        if self.scene is Screen.RESULT and event.key == pygame.K_r:
            self.start()
            return
        if self.scene is Screen.SETTINGS:
            if event.key == pygame.K_ESCAPE:
                self.show(self.return_to)
                return
            if self.focus == 1 and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                self.volume_by(10 if event.key == pygame.K_RIGHT else -10)
                return
        options = self.menu()
        if options:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.focus = (self.focus - 1) % len(options)
            elif event.key in (pygame.K_DOWN, pygame.K_TAB, pygame.K_s):
                self.focus = (self.focus + 1) % len(options)
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                self.activate(options[self.focus])
            return
        if self.scene is Screen.PLAY and event.key in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
            self.queued_jump = True

    def update(self, seconds, direction=0, held=False):
        if self.scene is not Screen.PLAY:
            return
        self.remainder += min(MAX_FRAME, max(0, seconds))
        while self.remainder >= STEP:
            grounded = self.game.player.grounded
            shards = self.game.shards
            self.game.advance(direction, self.queued_jump, held, STEP)
            if self.game.shards != shards:
                self.sound.play("chip", self.settings)
            if grounded and self.game.player.vy < 0:
                self.sound.play("takeoff", self.settings)
            elif not grounded and self.game.player.grounded:
                self.sound.play("land", self.settings)
            self.queued_jump = False
            self.remainder -= STEP
            if self.game.reason:
                self.sound.play("end", self.settings)
                best, updated = update_record(self.progress, self.game.score)
                self.new_record = updated and best > self.record
                self.record = max(self.record, best)
                self.show(Screen.RESULT)
                break

    def render(self, surface):
        if self.scene is Screen.START:
            start_view(surface, self.game, self.menu(), self.focus)
        elif self.scene is Screen.SETTINGS:
            settings_view(surface, self.menu(), self.focus)
        else:
            play(surface, self.game, self.settings.reduced)
            if self.scene is Screen.PAUSE:
                pause_view(surface, self.menu(), self.focus)
            elif self.scene is Screen.RESULT:
                result_view(surface, self.game, self.record, self.new_record, self.menu(), self.focus)


def movement(keys):
    right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
    left = keys[pygame.K_LEFT] or keys[pygame.K_a]
    held = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
    return int(right) - int(left), held


def run():
    pygame.mixer.pre_init(RATE, -16, 1, 256)
    pygame.init()
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        frame = pygame.Surface((WIDTH, HEIGHT)).convert()
        pygame.display.set_caption("Brinco Mineral")
        clock = pygame.time.Clock()
        app = App()
        while app.running:
            seconds = clock.tick(60) / 1000
            for event in pygame.event.get():
                app.handle(event, pygame.display.get_surface().get_size())
            app.update(seconds, *movement(pygame.key.get_pressed()))
            app.render(frame)
            screen = pygame.display.get_surface()
            area = viewport(screen.get_size())
            screen.fill("#0d161c")
            screen.blit(frame if area.size == frame.get_size() else pygame.transform.smoothscale(frame, area.size), area)
            pygame.display.flip()
    finally:
        pygame.quit()
