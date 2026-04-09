from dataclasses import dataclass


@dataclass(frozen=True)
class Crystal:
    x: int
    y: int
