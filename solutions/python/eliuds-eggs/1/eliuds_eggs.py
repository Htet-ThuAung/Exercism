"""Counting the number eggs in the farm"""
def egg_count(display_value):
    """
    Args:
        display_value(int): the decimal value to convert
        
    Returns:
        str: count of the binary '1'
    """ 
    return bin(display_value)[2:].count("1")