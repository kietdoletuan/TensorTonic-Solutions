def basic_probability(p_a: float, p_b: float, p_a_and_b: float) -> list:
    """
    Returns four probability values in the required order. Rounding them to four decimals is optional.
    """
    a_or_b = p_a + p_b - p_a_and_b
    not_a = 1 - p_a
    not_b = 1 - p_b
    only_a = p_a - p_a_and_b

    return [a_or_b, not_a, not_b, only_a]