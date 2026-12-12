"""Finding the potential trees where you could build your tree house"""
def saddle_points(matrix):
    """
    Finding the maximun row value and
    minimum column value
    """
    if not matrix:
        return []

    expected_legth = len(matrix[0])
    for row in matrix:
        if len(row) != expected_legth:
            raise ValueError("irregular matrix")
    
    result = []           
    for row_index, row in enumerate(matrix):
        for col_index, value in enumerate(row):
            column = []
            for r in matrix:
                column.append(r[col_index])

            if value == max(row) and value == min(column):
                result.append(
                    {
                        "row": row_index +1,
                        "column": col_index + 1
                     }
                )
    return result