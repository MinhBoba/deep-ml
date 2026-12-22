def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    row = len(matrix)
    col = len(matrix)
    if row != col:
        return False
    if row == 0:
        return (1, 0)
    trace = float(sum(matrix[i][i] for i in range(row)))
    new_matrix = [[float(x) for x in row] for row in matrix]
    det = 1
    for i in range(row):
        pivot_row = max(range(i, row),key = lambda r: abs(new_matrix[r][i]))
        if abs(new_matrix[pivot_row][i]) < 1e-12:
            return (0.0, trace)

        if pivot_row != i:
            new_matrix[pivot_row], new_matrix[i] = new_matrix[i], new_matrix[pivot_row]
            det = -det

        pivot = new_matrix[i][i]
        det *= pivot

        for j in range(i+1, row):
            factor = new_matrix[j][i] / pivot
            for k in range(i+1, row):
                new_matrix[j][k] -= factor * new_matrix[i][k]
        
    return (det, trace)
        
        

        
        