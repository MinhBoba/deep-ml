import math

def shadow(arrow, direction):
    dot = arrow[0] * direction[0] + arrow[1] * direction[1]
    magnitude = math.sqrt(direction[0]**2 + direction[1]**2)

    return dot / magnitude