def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    new_matrix = []
    for row_a in a:
        new_row = []
        for column_b in range(len(b[0])):
            value = 0
            for column_a in range(len(a[0])):
                value += row_a[column_a] * b[column_a][column_b]
            new_row.append(value)
        new_matrix.append(new_row)
    return new_matrix 