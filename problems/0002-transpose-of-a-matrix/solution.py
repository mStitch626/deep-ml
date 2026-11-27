def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    n, m = len(a), len(a[0])
    aT=[]
    for i in range(m):
        rowT = []
        j = 0
        for row in a:
            rowT.append(row[i])
        aT.append(rowT)
    return aT