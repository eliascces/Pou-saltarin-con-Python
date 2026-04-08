from math import exp


def follow(current, target, seconds):
    return current + (target - current) * (1 - exp(-6.2 * seconds))

def framing(player):
    return max(0, player.x - 300 + player.vx * .22)
