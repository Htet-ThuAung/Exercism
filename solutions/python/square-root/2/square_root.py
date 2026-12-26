"""Calculating the square root of a given number"""
def square_root(number):
    """
    Arguments:
        number(int): the given number
    Returns:
        int: the square root of the number
    """
    for num in range(number + 1):
        if num * num == number:
            return num
        if num * num > number:
            break
    return None
