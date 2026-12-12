import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    for i in range(len(x)):
        x[i] = np.abs(x[i] - (1-p))
    
    return {
        "pmf": x,
        "mean": np.mean(p),
        "variance": p*(1-p)
    }
    pass