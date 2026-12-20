def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if not a or len(a[0]) != len(b):
        return -1
    res = []
    for row_a in a:
        value = 0
        for column_a in range(len(row_a)):
            value += row_a[column_a] * b[column_a]
        res.append(value)
    return res