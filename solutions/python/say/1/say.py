"""Expressing number in English words"""
def say(number):
    """
    Arguments:
        number(int): the input number
    Returns:
        str: number in words
    """
    ones = {
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
    }

    teens = {
        10: "ten",
        11: "eleven",
        12: "twelve",
        13: "thirteen",
        14: "fourteen",
        15: "fifteen",
        16: "sixteen",
        17: "seventeen",
        18: "eighteen",
        19: "nineteen",
    }

    tens = {
        20: "twenty",
        30: "thirty",
        40: "forty",
        50: "fifty",
        60: "sixty",
        70: "seventy",
        80: "eighty",
        90: "ninety"
    }

    scales = {
        1000000000: "billion",
        1000000: "million",
        1000: "thousand",
        100: "hundred"
    }
    
    if  number < 0 or number > 999999999999:
        raise ValueError("input out of range")
    
    if number == 0:
        return "zero"
    
    if number in ones:
        return ones[number]
    
    if number in teens:
        return teens[number]
    
    if number in tens:
        return tens[number]

    for divisor, word in scales.items():
        if number >= divisor:
            quotient = number // divisor
            remainder = number % divisor
            if remainder == 0:
                return say(quotient) + " " + word

            return say(quotient) + " " + word + " " + say(remainder)
          
    else:
        num_ten = 10 * (number // 10)
        num = number % 10
        result = tens[num_ten] + "-"+ ones[num]

    return result