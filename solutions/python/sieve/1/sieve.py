"Finding all prime numbers less than or equal to a given number"
def primes(limit):
    """Parameters:
        limit(int): the maximum limit of the number
        Returns:
            list: the list of prime numbers
    """
    numbers = set(range(2, limit+1))
    
    for prime in range(2, limit+1):
        if prime in numbers:
            numbers -= set(range(2 * prime, limit +1, prime))
    return list(numbers)