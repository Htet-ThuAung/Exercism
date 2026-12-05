"""Changing the data format of letters and their point values in the game"""
def transform(legacy_data):
    """
    Parameters:
        legacy_data(dict): point to letter dict
    Returns:
        dict: transform data of letter to point dict
    """
    new_items = {}
    for score, letters in legacy_data.items():
        for letter in letters:
            new_items[letter.lower()] = score

    return new_items