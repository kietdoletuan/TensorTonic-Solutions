import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns the requested percentiles as a float64 array.
    """
    values = np.asarray(x, dtype=np.float64)
    levels = np.asarray(q, dtype=np.float64)
    
    return np.asarray(np.percentile(values, levels, method="linear"), dtype=np.float64)
        