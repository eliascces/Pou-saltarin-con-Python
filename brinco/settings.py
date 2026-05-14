from dataclasses import dataclass


@dataclass
class Settings:
    reduced: bool = False
    volume: int = 60
    muted: bool = False
