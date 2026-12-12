import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    centre_x = X - np.mean(X, axis=0)
    cov_matrix = ((centre_x.T)@(centre_x)) / (len(X) - 1)
    return cov_matrix
    pass