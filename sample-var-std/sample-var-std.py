import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """ 
    return {
        "variance": (np.sum((x - np.mean(x)) ** 2)) / (len(x) - 1),
        "standard_deviation": np.sqrt((np.sum((x - np.mean(x)) ** 2)) / (len(x) - 1))
    }