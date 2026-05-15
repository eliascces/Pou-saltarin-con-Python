from array import array
from math import sin, tau

import pygame

RATE = 22050


def tone(start, end, duration):
    count = int(RATE * duration)
    samples = array("h")
    phase = 0.0
    for index in range(count):
        t = index / count
        phase += tau * (start + (end-start) * t) / RATE
        envelope = min(1.0, index / 60) * (1-t)**2
        samples.append(int((sin(phase) * .84 + sin(phase * 2) * .16) * envelope * 9400))
    return pygame.mixer.Sound(buffer=samples)


class Sound:
    def __init__(self):
        try:
            self.sounds = self.load()
        except pygame.error:
            self.sounds = {}

    def load(self):
        if pygame.mixer.get_init() != (RATE, -16, 1):
            return {}
        return {"takeoff": tone(330,560,.12), "land": tone(146,91,.11),
                "chip": tone(685,988,.15), "end": tone(208,116,.22)}

    def play(self, event, settings):
        effect = self.sounds.get(event)
        if effect and settings.volume and not settings.muted:
            effect.set_volume(settings.volume / 100)
            effect.play()
