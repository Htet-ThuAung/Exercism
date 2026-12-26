"""Finding the difference between the square of the sum and the sum of the
squares of the first N natural numbers.
"""
def square_of_sum(number):
    """Finding the the square of the sum of numbers"""
    total = 0
    for num in range(number+1):
        total += num
    return total ** 2

def sum_of_squares(number):
    """Finding the sum of the squared numbers"""
    total = 0
    for num in range(number + 1):
        total += num**2
    return total

def difference_of_squares(number):
    """Finding the difference of the two"""
    return square_of_sum(number) - sum_of_squares(number)