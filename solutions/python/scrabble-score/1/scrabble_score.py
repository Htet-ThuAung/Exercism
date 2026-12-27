"""
Computing a word's Scrabble score by summing the values of
its letters
"""
def score(word):
    """
    Arguments:
        word(str): the word to compute
    Returns:
        int: the scrabble score
    """
    letter_points = {
        ("A","E","I","O","U","L","N","R","S","T"): 1,
        ("D","G"): 2,
        ("B", "C", "M", "P"): 3,
        ("F","H","V","W","Y"): 4,
        ("K",): 5,
        ("J", "X"): 8,
        ("Q", "Z"): 10,
    }

    total = 0
    for letter in word.upper():
        for letters, value in letter_points.items():
            if letter in letters:
                total+= value
                break
    return total
    