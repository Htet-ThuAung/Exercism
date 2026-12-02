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
    n = ord(letter) - ord("A")
    rows = []
    width = 2 * n + 1
    
    for index in range(n + 1):
        character = chr(ord("A") + index)
        if index == 0:
            row = character.center(width)
        else:
            row = (
                character + 
                " " * (2 * index - 1)
                + character).center(width)

        rows.append(row)
        diamond = rows + rows[-2::-1]
    return diamond
        
            
        