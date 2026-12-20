def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    col_len = len(a)
    row_len = len(a[0])
    new_matrix = [[0] * col_len for _ in range(row_len)]
    for col in range(col_len):
        for row in range(row_len):
            new_matrix[row][col] = a[col][row]
    return new_matrix 