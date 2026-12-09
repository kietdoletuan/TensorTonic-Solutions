import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    prob = {0 : 1 - p, 1: p}
    pmf = [prob[i] for i in x]
    return {
        "pmf" : pmf,
        "mean" : p,
        "variance" : p*(1-p)
    }