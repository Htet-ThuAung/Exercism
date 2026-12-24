"""Translating color bands to human-readable labels."""
def label_decoder(colors):
    """
    Arguments:
        colors(list): the list of the colors
    Returns:
        Resistor color values and its tolerance.
    """
    color = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }

    tolerance = {
        "grey": 0.05,
        "violet": 0.1,
        "blue": 0.25,
        "green": 0.5,
        "brown": 1,
        "red": 2,
        "gold": 5,
        "silver": 10,
    }

    color_value = 0
    if len(colors) == 1:
        color_value = color[colors[-1]]
        return f"{color_value:g} ohms"


    *res_colors, multiplier, tol = colors
    for index,res_col in enumerate(res_colors):
        color_value += color[res_col] * 10**(len(res_colors)- index -1 ) * (10**color[multiplier])

    if color_value >= 10**6:
        color_value /= 10**6
        return f"{color_value:g} megaohms ±{tolerance[tol]}%"

    if color_value >= 10**3:
        color_value /= 10**3
        return f"{color_value:g} kiloohms ±{tolerance[tol]}%"
    
    return f"{color_value:g} ohms ±{tolerance[tol]}%"