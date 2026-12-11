from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean_value = np.mean(x)
    median_value = np.median(x)
    frequency = Counter(x)
    mode_value = frequency.most_common(1)
    return {
        "mean": mean_value,
        "median": median_value,
        "mode": mode_value[0][0]
    }
    pass