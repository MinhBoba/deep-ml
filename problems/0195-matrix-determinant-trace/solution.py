def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    n = len(matrix)
    if n == 0:
        return (1.0, 0.0)
    if any(len(row) != n for row in matrix):
        raise ValueError("Input must be a square matrix.")

    # 1. Trace: sum of the main diagonal
    trace = float(sum(matrix[i][i] for i in range(n)))

    # 2. Determinant: Gaussian elimination with partial pivoting
    # Copy the matrix so we don't mutate the caller's input
    mat = [list(map(float, row)) for row in matrix]
    det = 1.0

    for i in range(n):
        # Partial pivoting: find the row with the largest absolute value in column i
        pivot_row = max(range(i, n), key=lambda r: abs(mat[r][i]))

        # If the largest available pivot is effectively zero, the matrix is singular
        if abs(mat[pivot_row][i]) < 1e-12:
            return (0.0, trace)

        # Swap rows if needed; each swap flips the sign of the determinant
        if pivot_row != i:
            mat[i], mat[pivot_row] = mat[pivot_row], mat[i]
            det = -det

        pivot = mat[i][i]
        det *= pivot

        # Eliminate all entries below the pivot in column i
        for j in range(i + 1, n):
            factor = mat[j][i] / pivot
            for k in range(i + 1, n):
                mat[j][k] -= factor * mat[i][k]

    return (det, trace)