"""Given a string of digits, output the contiguous substrings of length n"""
def slices(series, length):
    """
    Arguments:
        series(str): the input string
        length(num): the slice length
    Returns:
        list of strings: the contiguous substrings
    """
    if series == "":
        raise ValueError("series cannot be empty")

    if length == 0:
        raise ValueError("slice length cannot be zero")

    if length < 0:
        raise ValueError("slice length cannot be negative")

    if length > len(series):
        raise ValueError("slice length cannot be greater than series length")

    result = []

    for num in range(len(series) - length + 1):
        result.append(series[num: num+length])

    return result
