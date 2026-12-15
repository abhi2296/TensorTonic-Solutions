import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # B=np.asarray(A)
    rows=len(A)
    cols=len(A[0])
    B=np.zeros((cols, rows))
    for i in range(rows):
        for j in range(cols):
            B[j][i]=A[i][j]

    return B
    pass
