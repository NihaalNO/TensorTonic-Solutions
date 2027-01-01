import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    covariance = ((X - np.mean(X, axis=0)).T)@(X - np.mean(X, axis=0)) / (len(X) - 1)
    deviation = np.std(X, axis=0, ddof=1)

    correlation = covariance/np.outer(deviation,deviation)
    return correlation
    pass