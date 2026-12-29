"""Cleaning up the phone number"""
class PhoneNumber:
    """Initializing the phone number"""
    def __init__(self, number):
        self.clean_number(number)

    def clean_number(self, number):
        """Validating and cleaning phone number"""
        allowed_format = {" ", "-", "(", ")", "+", "."}
        result = []
        for digit in number:
            if str.isalpha(digit):
                raise ValueError("letters not permitted")
                
            if not digit.isdigit() and digit not in allowed_format:
                raise ValueError("punctuations not permitted")
                
            if digit.isdigit():
                result.append(digit)
        
        if len(result) < 10:
            raise ValueError("must not be fewer than 10 digits")
            
        if len(result) > 11:
            raise ValueError("must not be greater than 11 digits")

        if len(result) == 11:
            if result[0] != "1":
                raise ValueError("11 digits must start with 1")
            result = result[1:]
                
        if result[0] == "0":
            raise ValueError("area code cannot start with zero")

        if result[0] == "1":
            raise ValueError("area code cannot start with one")
        
        if result[3] == "0":
            raise ValueError("exchange code cannot start with zero")

        if result[3] == "1":
            raise ValueError("exchange code cannot start with one")
        
        self.number = "".join(result)
        self.area_code = self.number[:3]

    def pretty(self):
        """returning phone number as a pretty format"""
        exchanged_code = self.number[3:6]
        sub_number = self.number[6:]
        
        return f"({self.area_code})-{exchanged_code}-{sub_number}"