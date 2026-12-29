"""Given a position of two queens on a chess booard,
deciding whether or not they are positioned to attack each other
"""
class Queen:
    """Validating the queens input"""
    def __init__(self, row, column):

        self.row = row
        self.column = column

        if self.row < 0:
            raise ValueError("row not positive")
        if self.row > 7:
            raise ValueError("row not on board")
        if self.column < 0:
            raise ValueError("column not positive")
        if self.column > 7:
            raise ValueError("column not on board")

    def can_attack(self, another_queen):
        """
        Determining whether two can attack or not
        """
        if self.row == another_queen.row and self.column == another_queen.column:
            raise ValueError("Invalid queen position: both queens in the same square")
        
        if self.row == another_queen.row or self.column == another_queen.column:
            return True
        
        if abs(self.row - another_queen.row) == abs(self.column - another_queen.column):
            return True

        return False

        
