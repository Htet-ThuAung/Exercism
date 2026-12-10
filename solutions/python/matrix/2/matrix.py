"""Given a strin representing a matrix, return the matrix"""
class Matrix:
    """class representing a matrix"""
    def __init__(self, matrix_string):
        """
        Arguments:
            matrix_string(str): the input matrix string
        Returns:
            list:
                the matrix
        """
        rows = matrix_string.split("\n")
        self.matrix = []
        for row in rows:
            self.matrix.append([int(num) for num in row.split()])

    def row(self, index):
        """calling individual row
        arguments(index): the index of the row
        """
        return self.matrix[index - 1]


    def column(self, index):
        """calling individual column
        arguments(index): the index of the column
        """
        return [row[index - 1] for row in self.matrix]
