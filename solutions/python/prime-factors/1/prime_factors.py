"""
Computing the prime factors of a given natural number.
"""
def factors(value):
    """
    Arguments:
        value(int): the number to factorize
    Returns:
        list: the prime factor list
    """
    prime_factors = []
    divisor = 2
    while value > 1:
        if value %  divisor == 0:
            prime_factors.append(divisor)
            value //=  divisor
        else:
            divisor += 1

    return prime_factors