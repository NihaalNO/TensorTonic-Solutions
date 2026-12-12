import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    matrix = np.array(matrix, dtype=float)

    if norm_type == "l1":
        norm_x = np.sum(np.abs(matrix), axis=axis, keepdims=True)

    elif norm_type == "l2":
        norm_x = np.sqrt(np.sum(matrix ** 2, axis=axis, keepdims=True))

    elif norm_type == "max":
        norm_x = np.max(np.abs(matrix), axis=axis, keepdims=True)

    else:
        raise ValueError("Invalid norm_type")

    norm_x = np.where(norm_x == 0, 1, norm_x)

    return matrix / norm_x