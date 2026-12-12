import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    return (((X - np.mean(X, axis=0)).T)@(X - np.mean(X, axis=0))) / (len(X) - 1)
    pass