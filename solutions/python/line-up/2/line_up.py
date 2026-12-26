"""
Given a name and number, produce a sentence using that name and number
"""
def line_up(name, number):
    """
    Arguments:
        name(str): the name of the customer
        number(int): the token number
    Returns:
        str: the proper english sentence with name and number on it.
    """
    suffixes = {
        1: "st",
        2: "nd",
        3: "rd"
    }
    if number % 100 in {11, 12, 13}:
        suffix = "th"
    else:
        suffix = suffixes.get(number % 10, "th")
    return f"{name}, you are the {number}{suffix} customer we serve today. Thank you!"