"""Given a list of inputs, generate a relevant proverb"""
def proverb(*items, qualifier=None):
    """
    Arguments:
        item: A list of words to write a proverbial rythme
        qualifier: the last item of the text
    Returns: The complete rythme text
    """
    if not items:
        return []
    verse = []
    for first, second in zip(items, items[1:]):
        verse.append(f"For want of a {first} the {second} was lost.")

    if qualifier:
        first_item = f"{qualifier} {items[0]}"
    else:
        first_item = items[0]
    verse.append(f"And all for the want of a {first_item}.")
    return verse
            