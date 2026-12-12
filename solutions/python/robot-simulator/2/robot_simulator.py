"""Robot simulator to verify robot movements."""
# Globals for the directions
# Change the values as you see fit
EAST = "E"
NORTH = "N"
WEST = "W"
SOUTH = "S"


class Robot:
    """Initializing the robot direction and position
    """
    DIRECTIONS = [NORTH, EAST, SOUTH, WEST]

    def __init__(self, direction=NORTH, x_pos=0, y_pos=0):
        self.direction = direction
        self.x_pos = x_pos
        self.y_pos = y_pos

    @property
    def coordinates(self):
        """Coordinates of robot current position
        """
        return (self.x_pos, self.y_pos)

    def turn_right(self):
        """Turning the robot RIGIT from current direction
        """
        for index, direction in enumerate(self.DIRECTIONS):
            if self.direction == direction:
                self.direction = self.DIRECTIONS[(index + 1) % 4]
                break

    def turn_left(self):
        """Turning the robot LEFT from current direction
        """
        for index, direction in enumerate(self.DIRECTIONS):
            if self.direction == direction:
                self.direction = self.DIRECTIONS[(index - 1) % 4]
                break
    
    def advance(self):
        """Moving positioin of the robot
        """
        if self.direction == NORTH:
            self.y_pos += 1
        if self.direction == SOUTH:
            self.y_pos -= 1
        if self.direction == EAST:
            self.x_pos += 1
        if self.direction == WEST:
            self.x_pos -= 1
            
    def move(self, instructions):
        """Moving the robot as instruction
        """
        for instruction in instructions:
            if instruction == "R":
                self.turn_right()
            elif instruction == "L":
                self.turn_left()
            elif instruction == "A":
                self.advance()