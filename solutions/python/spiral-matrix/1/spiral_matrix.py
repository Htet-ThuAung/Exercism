"""Returns a square of matrix of a given size"""
def spiral_matrix(size):
    """
    Arguments:
        size(int): the size of the matrix
    Returns:
        list: the spiral filled matrix
    """
    top = 0
    bottom = size - 1
    left = 0
    right = size - 1
    
    number = 1
  

    matrix = [[0 for col in range(size)] for row in range(size)]

    while left <= right and top <= bottom:
        for col in range(left, right + 1):
            matrix[top][col] = number
            number += 1
        top += 1


        for row in range(top, bottom + 1):
            matrix[row][right] = number
            number +=1
        right -= 1


        for col in range(right, left -1, -1):
            matrix[bottom][col] = number
            number += 1
        bottom -= 1

        
        for row in range(bottom, top -1, -1):
            matrix[row][left] = number
            number += 1
        left += 1
            
    return matrix