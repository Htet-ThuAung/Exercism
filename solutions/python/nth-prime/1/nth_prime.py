"""Given a number, Determine what the nth prime number is"""
def prime(number):
    """
    Argument:
        number(int): the nth number
    Return:
        int: the nth prime number
    """
    if number < 1:
        raise ValueError('there is no zeroth prime')
    count = 0
    candidate = 2

    while True:
        if is_prime(candidate):
            count += 1

            if count == number:
                return candidate 

        candidate += 1


def is_prime(number):
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


