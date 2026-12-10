"""Validate numbers using the Luhn algorithm."""
class Luhn:
    """Represent a number that can be validated using the Lunh formula."""
    def __init__(self, card_num):
        """Store the number to be validated."""
        self.card_num = card_num

    def valid(self):
        """
        Determine whether the stored number is valid.
        
        Returns:
            bool: True if the number passes the Luhn check,
            otherwise False.
        """
        total = 0
        card_num = self.card_num.replace(" ","")

        if not card_num.isdigit():
            return False
        
        if len(card_num) <= 1:
            return False

        reversed_card_num = card_num[::-1]

        for index, num in enumerate(reversed_card_num):
            if index % 2 == 1:
                num = int(num) * 2
                if num > 9:
                    num -= 9
                total += int(num)
            else:
                total += int(num)
        return total % 10 == 0