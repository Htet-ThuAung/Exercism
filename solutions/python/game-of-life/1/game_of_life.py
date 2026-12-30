"""Given a matrix of 1s and 0s, apply the given rules
to each cell, and return the next generation"""
def tick(matrix):
    """
    Arguments:
        matrix: the given matrix
    Returns:
        matrix: the new generated matrix
    """
    if not matrix:
        return []

    new_matrix = [
        [0 for _ in row]
        for row in matrix
    ]

    for row in range(len(matrix)):
        for col in range(len(matrix[row])):
            alive_neighbors = 0

            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue

                    neighbor_row = row + dr
                    neighbor_col = col + dc

                    if not 0 <= neighbor_row <= len(matrix) - 1:
                        continue

                    if not 0 <= neighbor_col <= len(matrix[neighbor_row]) -1:
                        continue

                    if matrix[neighbor_row][neighbor_col] == 1:
                        alive_neighbors += 1

            if matrix[row][col] == 1:
                if alive_neighbors < 2 or alive_neighbors > 3:
                    new_matrix[row][col] = 0
                else:
                    new_matrix[row][col] = 1

            if matrix[row][col] == 0 and alive_neighbors == 3:
                new_matrix[row][col] = 1

    return new_matrix
