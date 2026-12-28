import random
import string

"""Managing robot factory settings."""
class Robot:
    """Represent a robot with a unique, randomly generated name."""
    used_names = set()

    def __init__(self):
        """Initializing a robot and assign it a unique name."""
        self.generate_name()


    def generate_name(self):
        """Generate and assign unused name containing two letters 
        and three digits"""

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
        """Reset the robot by assigning it a new, unused name."""
        self.generate_name()