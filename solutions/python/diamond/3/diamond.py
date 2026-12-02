"""The diamond kata takes as its input a letter, and 
outputs it in a diamond shape.
"""
def rows(letter):
    """
    Args:
        letter(str): input string
    Returns:
        str: diamond shape of the letter
    """
    order = ord(letter) - ord("A")
    results = []
    width = 2 * order + 1
    
    for index in range(order + 1):
        character = chr(ord("A") + index)
        if index == 0:
            row = character.center(width)
        else:
            row = (
                character + 
                " " * (2 * index - 1)
                + character).center(width)

        results.append(row)
        diamond = results + results[-2::-1]
    return diamond
        
            
        