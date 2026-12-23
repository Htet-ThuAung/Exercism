"""Calculating the largest product from a digit string of fixed size"""
def largest_product(series, size):
    """
    Arguments:
        series(str): string of digits
        size(int): the size of the string to apply product
    Returns:
        the largest number from a product string of a fixed size
    """
    if size < 0:
        raise ValueError("span must not be negative")

    if size > len(series):
        raise ValueError("span must not exceed string length")

    if series and  not series.isdigit():
        raise ValueError("digits input must only contain digits")

    if size == 0:
        return 1

    result = []
    for index in range(len(series) - size+1):

        groups = series[index:size+index]

        numbers = [int(character) for character in groups]

        product = 1
        for num in numbers:
            product *= num

        result.append(product)

    return max(result)