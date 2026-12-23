def average_speed(speeds):
    total_distance = len(speeds)
    total_time = 0

    for speed in speeds:
        total_time += 1 / speed

    return total_distance / total_time