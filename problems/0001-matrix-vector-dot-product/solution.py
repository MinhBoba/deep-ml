def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if not a or len(a[0]) != len(b):
        return -1
    result = []
    for row in a:
        value = 0
        for j in range(len(b)):
            value += row[j] * b[j]
        result.append(value)
    return result