"""
Converting a number from Arabic numerals to Roman numerals.
"""
def roman(number):
    """
    Parameneters:
        number(int): numeric number
    Returns:
        roman_numeral(int): roman numeric value
    """
    roman_values = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ]
    roman_number = []
    for value, symbol in roman_values:
        while number >= value:
            number = number - value

            roman_number.append(symbol)
    return "".join(roman_number)
