
def best_slope(xs, ys):
    numerator = sum(x * y for x, y in zip(xs, ys))
    denominator = sum(x * x for x in xs)

    return numerator / denominator
