import random
import string

class Robot:
    """Managing robot factory settings"""
    used_names = set()

    def __init__(self):

        while True:
            char1 = random.choice(string.ascii_uppercase)
            char2 = random.choice(string.ascii_uppercase)
            random_digits = [str(random.randint(0,9)) for _ in range(3)]
            number = "".join(random_digits)
            robot_name = char1 + char2 + number

            if robot_name not in self.used_names:
                self.used_names.add(robot_name)
                self.name = robot_name
                break

    def reset(self):
        self.__init__()