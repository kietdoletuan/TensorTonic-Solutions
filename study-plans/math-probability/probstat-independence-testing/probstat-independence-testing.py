import math

def independence_test(p_a: float, p_b: float, p_a_and_b: float) -> dict:
    """
    Returns the product and independence decision in a dictionary. Rounding the product is optional.
    """
    pab = p_a * p_b
    return {"p_a_times_p_b": pab, "is_independent": math.isclose(pab, p_a_and_b)}
    